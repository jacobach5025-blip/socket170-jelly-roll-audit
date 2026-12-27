#!/usr/bin/env python3
"""01_analyze_af3_10models.py — independent recomputation of the two-run,
10-model AlphaFold Server (AF3) test for Claude Conjecture #170
(naturally split jelly-roll "socket", Aquimonas voraii A0A1G6YD17).

Runs (each 5 models, indices 0-4, one seed per job):
  NAT   af3_mature_native    mature socket A0A1G6YD17(23-281, 259 aa) + native donor tag
                             VFADGFEGDAAVP (13 aa)                     seed 17002
  SHF   af3_mature_shuffled  same mature socket (259 aa) + composition-matched shuffled tag
                             GAVDFAPFEDGVA (13 aa)                     seed 17003
  (A third input, full-length socket 1-281 + native tag, seed 17001, was prepared
   but NOT run; it is validated in scripts/00_verify_phase1.py only.)

All metrics are recomputed from the raw AF3 output (summary_confidences_*.json,
full_data_*.json, model_*.cif, *_job_request.json, templates/).  Raw AF3
outputs are NOT redistributed (AlphaFold Server Output Terms of Use); point
--af3-root at the folder that holds the two run directories (default:
../../../research/socket-170).

Definitions
-----------
* ipTM / pTM / ranking_score / has_clash / fraction_disordered / chain_iptm /
  chain_ptm: read verbatim from summary_confidences_*.json.
* PAE minimum (cross-chain): minimum of the 259 x 13 off-diagonal token block of
  the token-level PAE matrix in full_data_*.json, in both directions:
  pae_min_A_to_B = min(PAE[A, B]) (the value quoted in the brief),
  pae_min_B_to_A = min(PAE[B, A]), pae_min_crosschain = min(both).
  (summary_confidences["chain_pair_pae_min"] carries the same two minima with
  ~0.05 A rounding/precision difference; both are stored.)
  pae_AB_mean = mean of PAE[A, B]; pae_AB_lt8 = count of A->B token pairs < 8 A.
* pLDDT: mean over C-alpha atoms (B_iso_or_equiv in the mmCIF).
  - plddt_socket_ca_mean: chain A (mature socket, 259 C-alpha)
  - plddt_tag_ca_mean/min/max: chain B (13-residue tag)
  - plddt_all_ca_mean: all 272 residues.
* Interface: minimum heavy-atom distance between chain B and chain A; number
  (and list) of chain A residues with any heavy atom <= 4.5 A from chain B
  ("pocket contact residues"); number (and list) of chain B residues <= 4.5 A
  from chain A; backbone N/O atom pairs between chain B and chain A <= 3.5 A
  (H-bond proxy).
* Tag backbone: beta-extended interior residue (2..12) when
  -160 <= phi <= -50 and 100 <= psi <= 180 degrees.
* Pocket overlap:
  - the reference pocket is the NAT model 0 contact-residue set (31 residues).
  - overlap_vs_nat_m0 = |pocket(model) & pocket(NAT m0)| and its fraction of 31.
  - 5x5 NAT x SHF matrices: count, fraction of the NAT_i pocket size, Jaccard.
  - consensus pocket = residues contacted in >= 3 of the 5 models of a run.
  - full-length numbering = mature numbering + 22 (UniProt A0A1G6YD17;
    signal peptide 1-22 excised).
* Conformational convergence (Kabsch C-alpha RMSD, SVD rigid-body fit, no
  reflection):
  - socket_ca_rmsd_to_run_m0_A: 259 chain-A C-alpha.
  - tag_pose_rmsd_to_run_m0_A: 13 chain-B C-alpha RMSD after superposing the
    model's 259 chain-A C-alpha onto run m0 (a pose deviation in the socket frame).
  - tag_centroid_shift_to_run_m0_A: distance between tag C-alpha centroids in
    that same socket frame.
  - within-run 5x5 full-complex (272 C-alpha) Kabsch RMSD matrix.
* Template hits: entries of templates/*_query_to_hit.json, with the PDB entry
  id read from the first line ("data_XXXX") of the matching template CIF.

Outputs (results/):
  af3_10model_table.csv      one row per model (10 rows)
  af3_10model_table.json     model rows + contact residue lists + matrices
  af3_summary.json           per-run ranges, paired deltas, overlap matrices, convergence
  verified_numbers.json      headline numbers, SHA-256 of the tables, job checks
"""
from __future__ import annotations

import argparse
import csv
import glob
import hashlib
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
WS = os.path.dirname(os.path.dirname(PKG))
DEFAULT_AF3_ROOT = os.path.join(WS, "research", "socket-170")

RUNS = [
    dict(key="NAT", folder="af3_mature_native", prefix="fold_socket170_a0a1g6yd17_mature_native",
         label="mature socket A0A1G6YD17 (23-281, 259 aa) + native tag VFADGFEGDAAVP (13 aa)",
         seed="17002", tag="VFADGFEGDAAVP", nA=259, nB=13, kind="native"),
    dict(key="SHF", folder="af3_mature_shuffled", prefix="fold_socket170_a0a1g6yd17_mature_shuffled",
         label="mature socket A0A1G6YD17 (23-281, 259 aa) + composition-matched shuffled tag GAVDFAPFEDGVA (13 aa)",
         seed="17003", tag="GAVDFAPFEDGVA", nA=259, nB=13, kind="shuffled"),
]
RUN_BY_KEY = {r["key"]: r for r in RUNS}
MATURE_OFFSET = 22  # mature residue i (1-based) = full-length UniProt residue i + 22
CONTACT_CUTOFF = 4.5
HBOND_CUTOFF = 3.5
PAE_STRONG = 8.0


# ----------------------------------------------------------------------------- cif / geometry
def parse_cif(path):
    """Minimal mmCIF ATOM-loop parser (label_asym_id / label_seq_id numbering)."""
    cols, rows = [], []
    with open(path) as fh:
        for line in fh:
            if line.startswith("_atom_site."):
                cols.append(line.split(".", 1)[1].strip())
            elif line.startswith("ATOM"):
                rows.append(line.split())
    idx = {c: k for k, c in enumerate(cols)}
    need = ["label_atom_id", "label_comp_id", "label_asym_id", "label_seq_id",
            "Cartn_x", "Cartn_y", "Cartn_z", "B_iso_or_equiv", "type_symbol"]
    for c in need:
        if c not in idx:
            raise KeyError(f"{path}: missing _atom_site.{c}")
    atoms = []
    for p in rows:
        atoms.append(dict(
            atom=p[idx["label_atom_id"]], comp=p[idx["label_comp_id"]],
            chain=p[idx["label_asym_id"]], resseq=int(p[idx["label_seq_id"]]),
            xyz=np.array([float(p[idx["Cartn_x"]]), float(p[idx["Cartn_y"]]), float(p[idx["Cartn_z"]])]),
            b=float(p[idx["B_iso_or_equiv"]]), elem=p[idx["type_symbol"]]))
    return atoms


def one_atom(atoms, chain, resseq, atom_name):
    for a in atoms:
        if a["chain"] == chain and a["resseq"] == resseq and a["atom"] == atom_name:
            return a["xyz"]
    raise KeyError(f"atom not found: chain {chain} res {resseq} {atom_name}")


def dihedral(a, b, c, d):
    b0 = a - b
    b1 = c - b
    b2 = d - c
    b1 = b1 / np.linalg.norm(b1)
    v = b0 - np.dot(b0, b1) * b1
    w = b2 - np.dot(b2, b1) * b1
    return float(np.degrees(np.arctan2(np.dot(np.cross(b1, v), w), np.dot(v, w))))


def kabsch_transform(P, Q):
    """Return (R, Pc, Qc) rotating P onto Q (min RMSD)."""
    Pc = P.mean(0)
    Qc = Q.mean(0)
    H = (P - Pc).T @ (Q - Qc)
    U, _S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    return R, Pc, Qc


def kabsch_rmsd(P, Q):
    R, Pc, Qc = kabsch_transform(P, Q)
    Pr = (P - Pc) @ R.T + Qc
    return float(np.sqrt(np.mean(np.sum((Pr - Q) ** 2, axis=1))))


def template_info(run_dir, prefix):
    """PDB entry ids and query coverage of the template hits for chains a and b."""
    out = {}
    tdir = os.path.join(run_dir, "templates")
    for ch in ("a", "b"):
        path = os.path.join(tdir, f"{prefix}_template_hits_chains_{ch}_query_to_hit.json")
        hits = []
        if os.path.exists(path):
            for h in json.load(open(path)):
                cif = os.path.join(tdir, h["name"])
                entry = None
                if os.path.exists(cif):
                    with open(cif) as fh:
                        first = fh.readline().strip()
                    if first.startswith("data_"):
                        entry = first.split("_", 1)[1].upper()
                hits.append({"template_file": h["name"], "pdb_entry": entry,
                             "n_query_residues": len(h["queryIndices"])})
        out[f"chain_{ch}"] = hits
    return out


# ----------------------------------------------------------------------------- per-model
def analyse_model(run, model_idx, af3_root):
    d = os.path.join(af3_root, run["folder"])
    pref = run["prefix"]
    conf = json.load(open(os.path.join(d, f"{pref}_summary_confidences_{model_idx}.json")))
    full = json.load(open(os.path.join(d, f"{pref}_full_data_{model_idx}.json")))
    atoms = parse_cif(os.path.join(d, f"{pref}_model_{model_idx}.cif"))

    pae = np.array(full["pae"], dtype=float)
    tchain = np.array(full["token_chain_ids"])
    tres = np.array(full["token_res_ids"])
    iA = np.where(tchain == "A")[0]
    iB = np.where(tchain == "B")[0]
    assert len(iA) == run["nA"] and len(iB) == run["nB"], (len(iA), len(iB))
    assert list(tres[iA]) == list(range(1, run["nA"] + 1))
    assert list(tres[iB]) == list(range(1, run["nB"] + 1))
    pAB = pae[np.ix_(iA, iB)]
    pBA = pae[np.ix_(iB, iA)]

    m = {
        "run": run["key"], "run_label": run["label"], "seed": run["seed"], "model": model_idx,
        "tag_sequence": run["tag"], "n_total_residues": run["nA"] + run["nB"],
        "iptm": conf.get("iptm"), "ptm": conf.get("ptm"), "ranking_score": conf.get("ranking_score"),
        "has_clash": conf.get("has_clash"), "fraction_disordered": conf.get("fraction_disordered"),
        "chain_iptm_A": conf["chain_iptm"][0], "chain_iptm_B": conf["chain_iptm"][1],
        "chain_ptm_A": conf["chain_ptm"][0], "chain_ptm_B": conf["chain_ptm"][1],
        "pae_min_A_to_B_A": round(float(pAB.min()), 2),
        "pae_min_B_to_A_A": round(float(pBA.min()), 2),
        "pae_min_crosschain_A": round(float(min(pAB.min(), pBA.min())), 2),
        "pae_mean_A_to_B_A": round(float(pAB.mean()), 2),
        "pae_mean_B_to_A_A": round(float(pBA.mean()), 2),
        "pae_AB_lt8_pairs": int((pAB < PAE_STRONG).sum()),
        "pae_AB_pairs_total": int(pAB.size),
        "pae_AB_lt8_fraction": round(float((pAB < PAE_STRONG).mean()), 3),
        "pae_summary_chain_pair_pae_min_A_to_B": conf["chain_pair_pae_min"][0][1],
        "pae_summary_chain_pair_pae_min_B_to_A": conf["chain_pair_pae_min"][1][0],
    }

    # ---- pLDDT (CA mean)
    ca = {(a["chain"], a["resseq"]): a["xyz"] for a in atoms if a["atom"] == "CA"}
    b_ca = {(a["chain"], a["resseq"]): a["b"] for a in atoms if a["atom"] == "CA"}
    assert len(ca) == run["nA"] + run["nB"]
    sock_vals = [b_ca[("A", r)] for r in range(1, run["nA"] + 1)]
    tag_vals = [b_ca[("B", r)] for r in range(1, run["nB"] + 1)]
    m["plddt_socket_ca_mean"] = round(float(np.mean(sock_vals)), 2)
    m["plddt_socket_ca_min"] = round(float(min(sock_vals)), 2)
    m["plddt_tag_ca_mean"] = round(float(np.mean(tag_vals)), 2)
    m["plddt_tag_ca_min"] = round(float(min(tag_vals)), 2)
    m["plddt_tag_ca_max"] = round(float(max(tag_vals)), 2)
    m["plddt_all_ca_mean"] = round(float(np.mean(sock_vals + tag_vals)), 2)
    m["plddt_tag_per_residue"] = [round(float(v), 1) for v in tag_vals]

    # ---- interface
    A = [a for a in atoms if a["chain"] == "A" and a["elem"] != "H"]
    B = [a for a in atoms if a["chain"] == "B" and a["elem"] != "H"]
    Ax = np.array([a["xyz"] for a in A])
    Bx = np.array([a["xyz"] for a in B])
    D = np.linalg.norm(Ax[:, None, :] - Bx[None, :, :], axis=2)
    m["interface_min_heavy_atom_A"] = round(float(D.min()), 2)
    a_min = {}
    for a, dd in zip(A, D.min(axis=1)):
        a_min[a["resseq"]] = min(a_min.get(a["resseq"], 99.0), float(dd))
    pocket = sorted(k for k, v in a_min.items() if v <= CONTACT_CUTOFF)
    m["socket_contact_residues_4p5A"] = len(pocket)
    m["socket_contact_residue_list_mature"] = pocket
    m["socket_contact_residue_list_full"] = [r + MATURE_OFFSET for r in pocket]
    b_min = {}
    for a, dd in zip(B, D.min(axis=0)):
        b_min[a["resseq"]] = min(b_min.get(a["resseq"], 99.0), float(dd))
    tag_con = sorted(k for k, v in b_min.items() if v <= CONTACT_CUTOFF)
    m["tag_contact_residues_4p5A"] = len(tag_con)
    m["tag_contact_residue_list"] = tag_con
    m["tag_min_distance_per_residue_A"] = {str(r): round(b_min[r], 2) for r in range(1, run["nB"] + 1)}
    bNO = [a for a in B if a["atom"] in ("N", "O")]
    aNO = [a for a in A if a["atom"] in ("N", "O")]
    hb = sum(1 for p in bNO for q in aNO if np.linalg.norm(p["xyz"] - q["xyz"]) <= HBOND_CUTOFF)
    m["backbone_hbonds_3p5A"] = hb

    # ---- tag backbone beta-extended residues (interior 2..12)
    dih, ext = {}, 0
    for r in range(2, run["nB"]):
        phi = dihedral(one_atom(atoms, "B", r - 1, "C"), one_atom(atoms, "B", r, "N"),
                       one_atom(atoms, "B", r, "CA"), one_atom(atoms, "B", r, "C"))
        psi = dihedral(one_atom(atoms, "B", r, "N"), one_atom(atoms, "B", r, "CA"),
                       one_atom(atoms, "B", r, "C"), one_atom(atoms, "B", r + 1, "N"))
        is_beta = (-160 <= phi <= -50) and (100 <= psi <= 180)
        dih[r] = [round(phi, 1), round(psi, 1), bool(is_beta)]
        ext += int(is_beta)
    n_int = run["nB"] - 2
    m["tag_beta_extended_residues"] = f"{ext}/{n_int}"
    m["tag_beta_extended_fraction"] = round(ext / n_int, 3)
    m["tag_backbone_dihedrals"] = dih
    return m, ca


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=DEFAULT_AF3_ROOT,
                    help="folder holding af3_mature_native/ and af3_mature_shuffled/")
    ap.add_argument("--outdir", default=os.path.join(PKG, "results"))
    ap.add_argument("--inputs-dir", default=os.path.join(PKG, "inputs"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    os.makedirs(args.outdir, exist_ok=True)

    # ---- verify submitted job requests against inputs/ JSONs
    job_checks = []
    input_by_seed = {}
    for f in sorted(glob.glob(os.path.join(args.inputs_dir, "af3_*.json"))):
        for job in json.load(open(f)):
            input_by_seed[str(job["modelSeeds"][0])] = (os.path.basename(f), job)
    for run in RUNS:
        jr = json.load(open(os.path.join(af3_root, run["folder"], run["prefix"] + "_job_request.json")))[0]
        in_name, in_job = input_by_seed[run["seed"]]
        seqs_jr = [s["proteinChain"]["sequence"] for s in jr["sequences"]]
        seqs_in = [s["proteinChain"]["sequence"] for s in in_job["sequences"]]
        ok = (str(jr["modelSeeds"][0]) == run["seed"] and jr["name"] == in_job["name"]
              and seqs_jr == seqs_in and seqs_jr[1] == run["tag"])
        job_checks.append(dict(run=run["key"], seed=run["seed"], job_name=jr["name"], input_file=in_name,
                               match=bool(ok), chain_lengths=[len(s) for s in seqs_jr],
                               tag_sequence=seqs_jr[1]))
        if not ok:
            raise SystemExit(f"job_request mismatch for {run['key']}")

    models, ca_by = [], {}
    for run in RUNS:
        for i in range(5):
            m, ca = analyse_model(run, i, af3_root)
            models.append(m)
            ca_by[(run["key"], i)] = ca

    def get(key, i):
        return [m for m in models if m["run"] == key and m["model"] == i][0]

    # ---- reference pocket = NAT model 0 contact-residue set (31 residues)
    ref_pocket = sorted(get("NAT", 0)["socket_contact_residue_list_mature"])
    for m in models:
        p = set(m["socket_contact_residue_list_mature"])
        ov = len(p & set(ref_pocket))
        m["pocket_overlap_vs_nat_m0_count"] = ov
        m["pocket_overlap_vs_nat_m0_fraction"] = round(ov / len(ref_pocket), 4)
        m["pocket_overlap_vs_nat_m0_pct"] = round(ov / len(ref_pocket) * 100, 1)
        m["pocket_jaccard_vs_nat_m0"] = round(ov / len(p | set(ref_pocket)), 3)

    # ---- 5x5 pocket overlap matrices (rows NAT i, cols SHF j)
    def pocket(i, key):
        return set(get(key, i)["socket_contact_residue_list_mature"])

    ov_count = np.zeros((5, 5), dtype=int)
    ov_frac = np.zeros((5, 5))
    ov_jac = np.zeros((5, 5))
    for i in range(5):
        a = pocket(i, "NAT")
        for j in range(5):
            b = pocket(j, "SHF")
            c = len(a & b)
            ov_count[i, j] = c
            ov_frac[i, j] = c / len(a)
            ov_jac[i, j] = c / len(a | b)
    within_nat_ov = np.zeros((5, 5), dtype=int)
    within_shf_ov = np.zeros((5, 5), dtype=int)
    for i in range(5):
        for j in range(5):
            within_nat_ov[i, j] = len(pocket(i, "NAT") & pocket(j, "NAT"))
            within_shf_ov[i, j] = len(pocket(i, "SHF") & pocket(j, "SHF"))

    # ---- consensus pockets (contacted in >=3 of 5 models of a run)
    def consensus(key, min_models=3):
        from collections import Counter
        c = Counter(r for i in range(5) for r in pocket(i, key))
        return sorted(r for r, v in c.items() if v >= min_models), c

    cons_nat, freq_nat = consensus("NAT")
    cons_shf, freq_shf = consensus("SHF")
    for key in ("NAT", "SHF"):
        for i in range(5):
            p = pocket(i, key)
            get(key, i)["overlap_with_nat_consensus_pct"] = round(len(p & set(cons_nat)) / len(cons_nat) * 100, 1)
            get(key, i)["overlap_with_shf_consensus_pct"] = round(len(p & set(cons_shf)) / len(cons_shf) * 100, 1)

    # ---- Kabsch C-alpha RMSD: within-run convergence + tag pose divergence
    def sock_arr(key, i):
        ca = ca_by[(key, i)]
        return np.array([ca[("A", r)] for r in range(1, 260)])

    def tag_arr(key, i):
        ca = ca_by[(key, i)]
        return np.array([ca[("B", r)] for r in range(1, 14)])

    within_full = {}
    within_sock = {}
    for key in ("NAT", "SHF"):
        Mf = np.zeros((5, 5))
        Ms = np.zeros((5, 5))
        for i in range(5):
            for j in range(5):
                Pf = np.vstack([sock_arr(key, i), tag_arr(key, i)])
                Qf = np.vstack([sock_arr(key, j), tag_arr(key, j)])
                Mf[i, j] = kabsch_rmsd(Pf, Qf)
                Ms[i, j] = kabsch_rmsd(sock_arr(key, i), sock_arr(key, j))
        within_full[key] = Mf
        within_sock[key] = Ms
    # tag pose deviation after superposition of the socket (chain A) onto run m0
    tag_pose_m0 = {}
    for key in ("NAT", "SHF"):
        R0, Pc0, Qc0 = kabsch_transform(sock_arr(key, 0), sock_arr(key, 0))  # identity reference
        ref_s = sock_arr(key, 0)
        ref_t = tag_arr(key, 0)
        ref_c = ref_t.mean(0)
        for i in range(5):
            S = sock_arr(key, i)
            T = tag_arr(key, i)
            R, Pc, Qc = kabsch_transform(S, ref_s)
            Sr = (S - Pc) @ R.T + Qc
            Tr = (T - Pc) @ R.T + Qc
            pose_rmsd = float(np.sqrt(np.mean(np.sum((Tr - ref_t) ** 2, axis=1))))
            shift = float(np.linalg.norm(Tr.mean(0) - ref_c))
            m = get(key, i)
            m["socket_ca_rmsd_to_run_m0_A"] = round(kabsch_rmsd(S, ref_s), 3)
            m["tag_pose_rmsd_to_run_m0_A"] = round(pose_rmsd, 2)
            m["tag_centroid_shift_to_run_m0_A"] = round(shift, 2)
            m["full_complex_ca_rmsd_to_run_m0_A"] = round(float(within_full[key][i, 0]), 3)
            tag_pose_m0[f"{key}{i}"] = {"tag_pose_rmsd_A": round(pose_rmsd, 2),
                                        "tag_centroid_shift_A": round(shift, 2)}
    # cross-run tag pose deviation: NAT i vs SHF j after socket superposition
    cross_pose = np.zeros((5, 5))
    for i in range(5):
        Si, Ti = sock_arr("NAT", i), tag_arr("NAT", i)
        for j in range(5):
            Sj, Tj = sock_arr("SHF", j), tag_arr("SHF", j)
            R, Pc, Qc = kabsch_transform(Sj, Si)
            Tjr = (Tj - Pc) @ R.T + Qc
            cross_pose[i, j] = float(np.sqrt(np.mean(np.sum((Tjr - Ti) ** 2, axis=1))))

    # ---- template hits
    tpl = {}
    for run in RUNS:
        d = os.path.join(af3_root, run["folder"])
        tpl[run["key"]] = template_info(d, run["prefix"])

    # ---- optional comparison with the AlphaFold DB v6 monomer model of A0A1G6YD17
    afdb_cif = os.path.join(af3_root, "raw", "afdb", "AF-A0A1G6YD17-F1-model_v6.cif")
    afdb_cmp = None
    if os.path.exists(afdb_cif):
        af_atoms = parse_cif(afdb_cif)
        af_ca = {(a["chain"], a["resseq"]): a["xyz"] for a in af_atoms if a["atom"] == "CA"}
        per_model = {}
        for key in ("NAT", "SHF"):
            for i in range(5):
                S = sock_arr(key, i)
                Q = np.array([af_ca[("A", r + MATURE_OFFSET)] for r in range(1, 260)])
                R, Pc, Qc = kabsch_transform(S, Q)
                dev = np.sqrt(np.sum(((S - Pc) @ R.T + Qc - Q) ** 2, axis=1))
                per_model[f"{key}{i}"] = {
                    "rmsd_259CA_A": round(float(np.sqrt(np.mean(dev ** 2))), 3),
                    "max_dev_A": round(float(dev.max()), 2),
                    "argmax_mature_res": int(dev.argmax()) + 1,
                    "argmax_full_res": int(dev.argmax()) + 1 + MATURE_OFFSET,
                }
                get(key, i)["afdb_v6_259CA_rmsd_A"] = per_model[f"{key}{i}"]["rmsd_259CA_A"]
        vals = [v["rmsd_259CA_A"] for v in per_model.values()]
        afdb_cmp = dict(
            reference="raw/afdb/AF-A0A1G6YD17-F1-model_v6.cif (full-length 1-281; AF3 chain A mature 1-259 matched to 23-281)",
            per_model=per_model,
            rmsd_range_A=[min(vals), max(vals)],
            max_dev_range_A=[min(v["max_dev_A"] for v in per_model.values()),
                             max(v["max_dev_A"] for v in per_model.values())],
        )

    # ---- write CSV / JSON
    cols = ["run", "seed", "model", "iptm", "ptm", "pae_min_A_to_B_A", "pae_min_B_to_A_A", "pae_min_crosschain_A",
            "pae_mean_A_to_B_A", "pae_AB_lt8_pairs", "plddt_socket_ca_mean", "plddt_tag_ca_mean",
            "plddt_tag_ca_min", "plddt_tag_ca_max", "plddt_all_ca_mean", "interface_min_heavy_atom_A",
            "socket_contact_residues_4p5A", "tag_contact_residues_4p5A", "backbone_hbonds_3p5A",
            "tag_beta_extended_residues", "pocket_overlap_vs_nat_m0_count", "pocket_overlap_vs_nat_m0_pct",
            "pocket_jaccard_vs_nat_m0", "socket_ca_rmsd_to_run_m0_A", "tag_pose_rmsd_to_run_m0_A",
            "tag_centroid_shift_to_run_m0_A", "afdb_v6_259CA_rmsd_A", "ranking_score", "has_clash", "fraction_disordered"]
    cols = [c for c in cols if c in models[0] or c in ("ranking_score", "has_clash", "fraction_disordered")]
    csv_path = os.path.join(args.outdir, "af3_10model_table.csv")
    with open(csv_path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for m in models:
            w.writerow(["" if m.get(c) is None else m.get(c) for c in cols])

    json_path = os.path.join(args.outdir, "af3_10model_table.json")
    json.dump(dict(
        af3_root=af3_root, job_checks=job_checks, models=models,
        reference_pocket_nat_m0=dict(mature=ref_pocket, full=[r + MATURE_OFFSET for r in ref_pocket], size=len(ref_pocket)),
        pocket_overlap_matrices=dict(
            note="rows = NAT model i, cols = SHF model j; count = |pocket_NAT_i & pocket_SHF_j|",
            NAT_x_SHF_count=ov_count.tolist(),
            NAT_x_SHF_fraction_of_NAT_i=[[round(float(x), 4) for x in row] for row in ov_frac],
            NAT_x_SHF_fraction_of_NAT_i_pct=[[round(float(x) * 100, 1) for x in row] for row in ov_frac],
            NAT_x_SHF_jaccard=[[round(float(x), 3) for x in row] for row in ov_jac],
            NAT_within_count=within_nat_ov.tolist(), SHF_within_count=within_shf_ov.tolist()),
        consensus_pockets=dict(
            NAT_ge3_5=dict(mature=cons_nat, full=[r + MATURE_OFFSET for r in cons_nat], size=len(cons_nat)),
            SHF_ge3_5=dict(mature=cons_shf, full=[r + MATURE_OFFSET for r in cons_shf], size=len(cons_shf)),
            contact_frequency_mature_NAT={str(k + MATURE_OFFSET): v for k, v in sorted(freq_nat.items())},
            contact_frequency_mature_SHF={str(k + MATURE_OFFSET): v for k, v in sorted(freq_shf.items())}),
        kabsch=dict(
            within_run_full_complex_272CA_RMSD_A={k: np.round(v, 3).tolist() for k, v in within_full.items()},
            within_run_socket_259CA_RMSD_A={k: np.round(v, 3).tolist() for k, v in within_sock.items()},
            tag_pose_NAT_i_vs_SHF_j_after_socket_align_A=np.round(cross_pose, 2).tolist()),
        template_hits=tpl,
        afdb_v6_comparison=afdb_cmp,
    ), open(json_path, "w"), indent=1, ensure_ascii=False)

    # ---- per-run summary
    def rng(vals):
        vals = [v for v in vals if v is not None]
        if not vals:
            return None
        return dict(min=float(min(vals)), max=float(max(vals)), mean=round(float(np.mean(vals)), 4),
                    median=float(np.median(vals)), n=len(vals))

    metrics = ["iptm", "ptm", "pae_min_A_to_B_A", "pae_min_B_to_A_A", "pae_min_crosschain_A", "pae_mean_A_to_B_A",
               "pae_AB_lt8_pairs", "plddt_socket_ca_mean", "plddt_tag_ca_mean", "plddt_all_ca_mean",
               "interface_min_heavy_atom_A", "socket_contact_residues_4p5A", "tag_contact_residues_4p5A",
               "backbone_hbonds_3p5A", "tag_beta_extended_fraction", "pocket_overlap_vs_nat_m0_count",
               "pocket_overlap_vs_nat_m0_pct", "socket_ca_rmsd_to_run_m0_A", "tag_pose_rmsd_to_run_m0_A",
               "tag_centroid_shift_to_run_m0_A", "ranking_score"]
    summary = dict(n_models=len(models), runs={})
    for run in RUNS:
        k = run["key"]
        ms = [m for m in models if m["run"] == k]
        entry = {mm: rng([m[mm] for m in ms]) for mm in metrics}
        entry["label"] = run["label"]
        entry["seed"] = run["seed"]
        entry["tag_sequence"] = run["tag"]
        entry["beta_extended"] = [m["tag_beta_extended_residues"] for m in ms]
        entry["pocket_sizes"] = [m["socket_contact_residues_4p5A"] for m in ms]
        entry["model_contact_lists_full"] = [m["socket_contact_residue_list_full"] for m in ms]
        summary["runs"][k] = entry

    def paired(a, b, mm):
        va = [m[mm] for m in models if m["run"] == a]
        vb = [m[mm] for m in models if m["run"] == b]
        d = [round(x - y, 4) for x, y in zip(va, vb) if x is not None and y is not None]
        return dict(a_minus_b=d, mean_delta=round(float(np.mean(d)), 4) if d else None,
                    all_greater=all(x > 0 for x in d), all_less=all(x < 0 for x in d)) if d else None

    summary["paired_deltas_NAT_minus_SHF"] = {
        mm: paired("NAT", "SHF", mm) for mm in
        ["iptm", "ptm", "pae_min_A_to_B_A", "pae_min_B_to_A_A", "pae_min_crosschain_A", "pae_mean_A_to_B_A",
         "plddt_socket_ca_mean", "plddt_tag_ca_mean", "interface_min_heavy_atom_A", "socket_contact_residues_4p5A",
         "tag_contact_residues_4p5A", "backbone_hbonds_3p5A", "tag_beta_extended_fraction",
         "pocket_overlap_vs_nat_m0_count", "tag_pose_rmsd_to_run_m0_A"]
    }
    summary["pocket_overlap"] = dict(
        reference_pocket_nat_m0_mature=ref_pocket, reference_pocket_size=len(ref_pocket),
        SHF_vs_NAT_m0_counts=[int(get("SHF", j)["pocket_overlap_vs_nat_m0_count"]) for j in range(5)],
        SHF_vs_NAT_m0_pct=[get("SHF", j)["pocket_overlap_vs_nat_m0_pct"] for j in range(5)],
        NAT_other_vs_NAT_m0_counts=[int(get("NAT", i)["pocket_overlap_vs_nat_m0_count"]) for i in range(1, 5)],
        NAT_other_vs_NAT_m0_pct=[get("NAT", i)["pocket_overlap_vs_nat_m0_pct"] for i in range(1, 5)],
        NAT_x_SHF_count=ov_count.tolist(),
        NAT_x_SHF_fraction_pct=[[round(float(x) * 100, 1) for x in row] for row in ov_frac],
        NAT_x_SHF_jaccard=[[round(float(x), 3) for x in row] for row in ov_jac],
        NAT_x_SHF_jaccard_range=[round(float(ov_jac.min()), 3), round(float(ov_jac.max()), 3)],
        consensus_NAT_size=len(cons_nat), consensus_SHF_size=len(cons_shf),
        consensus_NAT_mature=cons_nat, consensus_NAT_full=[r + MATURE_OFFSET for r in cons_nat],
        consensus_SHF_mature=cons_shf, consensus_SHF_full=[r + MATURE_OFFSET for r in cons_shf],
        union_NAT_size=len(set().union(*[pocket(i, "NAT") for i in range(5)])),
        union_SHF_size=len(set().union(*[pocket(i, "SHF") for i in range(5)])),
        intersection_NAT=sorted(set.intersection(*[pocket(i, "NAT") for i in range(5)])),
        intersection_SHF=sorted(set.intersection(*[pocket(i, "SHF") for i in range(5)])),
    )
    summary["convergence"] = dict(
        within_run_full_complex_272CA_RMSD_range_A={
            k: [round(float(v[~np.eye(5, dtype=bool)].min()), 3), round(float(v[~np.eye(5, dtype=bool)].max()), 3)]
            for k, v in within_full.items()},
        within_run_socket_259CA_RMSD_range_A={
            k: [round(float(v[~np.eye(5, dtype=bool)].min()), 3), round(float(v[~np.eye(5, dtype=bool)].max()), 3)]
            for k, v in within_sock.items()},
        tag_pose_rmsd_to_run_m0_A={"NAT": [get("NAT", i)["tag_pose_rmsd_to_run_m0_A"] for i in range(5)],
                                   "SHF": [get("SHF", i)["tag_pose_rmsd_to_run_m0_A"] for i in range(5)]},
        tag_centroid_shift_to_run_m0_A={"NAT": [get("NAT", i)["tag_centroid_shift_to_run_m0_A"] for i in range(5)],
                                        "SHF": [get("SHF", i)["tag_centroid_shift_to_run_m0_A"] for i in range(5)]},
        cross_run_tag_pose_NAT_i_vs_SHF_j_A=np.round(cross_pose, 2).tolist(),
        cross_run_tag_pose_range_A=[round(float(cross_pose.min()), 2), round(float(cross_pose.max()), 2)],
        cross_run_tag_pose_mean_A=round(float(cross_pose.mean()), 2),
    )
    summary["template_hits"] = tpl
    summary["afdb_v6_comparison"] = afdb_cmp

    sum_path = os.path.join(args.outdir, "af3_summary.json")
    json.dump(summary, open(sum_path, "w"), indent=1, ensure_ascii=False)

    # ---- verified_numbers.json
    def sha256(path):
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            h.update(fh.read())
        return h.hexdigest()

    verified = dict(
        n_models=len(models),
        runs={k: {
            "ipTM": [summary["runs"][k]["iptm"]["min"], summary["runs"][k]["iptm"]["max"],
                     summary["runs"][k]["iptm"]["mean"]],
            "pTM": [summary["runs"][k]["ptm"]["min"], summary["runs"][k]["ptm"]["max"]],
            "pae_min_crosschain_A": [summary["runs"][k]["pae_min_A_to_B_A"]["min"], summary["runs"][k]["pae_min_A_to_B_A"]["max"]],
            "pae_min_A_to_B_per_model": [m["pae_min_A_to_B_A"] for m in models if m["run"] == k],
            "plddt_socket_ca": [summary["runs"][k]["plddt_socket_ca_mean"]["min"], summary["runs"][k]["plddt_socket_ca_mean"]["max"]],
            "plddt_tag_ca": [summary["runs"][k]["plddt_tag_ca_mean"]["min"], summary["runs"][k]["plddt_tag_ca_mean"]["max"],
                             summary["runs"][k]["plddt_tag_ca_mean"]["mean"]],
            "plddt_tag_ca_per_model": [m["plddt_tag_ca_mean"] for m in models if m["run"] == k],
            "interface_min_heavy_atom_A": [summary["runs"][k]["interface_min_heavy_atom_A"]["min"],
                                            summary["runs"][k]["interface_min_heavy_atom_A"]["max"]],
            "socket_contact_residues_4p5A": [summary["runs"][k]["socket_contact_residues_4p5A"]["min"],
                                              summary["runs"][k]["socket_contact_residues_4p5A"]["max"]],
            "tag_contact_residues_4p5A": [summary["runs"][k]["tag_contact_residues_4p5A"]["min"],
                                           summary["runs"][k]["tag_contact_residues_4p5A"]["max"]],
            "backbone_hbonds_3p5A": [summary["runs"][k]["backbone_hbonds_3p5A"]["min"],
                                      summary["runs"][k]["backbone_hbonds_3p5A"]["max"]],
        } for k in ["NAT", "SHF"]},
        paired_deltas_NAT_minus_SHF=summary["paired_deltas_NAT_minus_SHF"],
        pocket_overlap=summary["pocket_overlap"],
        convergence=summary["convergence"],
        template_hits=tpl,
        afdb_v6_comparison=afdb_cmp,
        sha256=dict(af3_10model_table_csv=sha256(csv_path), af3_10model_table_json=sha256(json_path)),
        job_checks=job_checks,
    )
    json.dump(verified, open(os.path.join(args.outdir, "verified_numbers.json"), "w"), indent=1, ensure_ascii=False)

    # ---- console summary
    print("wrote", csv_path, json_path, sum_path)
    for k in ["NAT", "SHF"]:
        s = summary["runs"][k]
        def f(mm, nd=2):
            v = s[mm]
            return "NA" if v is None else f"{v['min']:.{nd}f}-{v['max']:.{nd}f} (mean {v['mean']:.{nd}f})"
        print(f"{k:4s} ipTM {f('iptm')} | PAE(A->B) {f('pae_min_A_to_B_A')} | tag pLDDT {f('plddt_tag_ca_mean')} | "
              f"socket pLDDT {f('plddt_socket_ca_mean')} | pocket {s['pocket_sizes']} | HB {s['backbone_hbonds_3p5A']['min']:.0f}-{s['backbone_hbonds_3p5A']['max']:.0f}")
    print("SHF vs NAT m0 pocket overlap:", summary["pocket_overlap"]["SHF_vs_NAT_m0_counts"],
          summary["pocket_overlap"]["SHF_vs_NAT_m0_pct"], "%")
    print("NAT(other) vs NAT m0 pocket overlap:", summary["pocket_overlap"]["NAT_other_vs_NAT_m0_counts"],
          summary["pocket_overlap"]["NAT_other_vs_NAT_m0_pct"], "%")
    print("paired deltas NAT-SHF:")
    for mm in ["iptm", "pae_min_A_to_B_A", "plddt_tag_ca_mean", "backbone_hbonds_3p5A", "socket_contact_residues_4p5A"]:
        p = summary["paired_deltas_NAT_minus_SHF"][mm]
        print(f"   {mm:30s} mean {p['mean_delta']} per-model {p['a_minus_b']} all_greater={p['all_greater']}")
    print("tag pose RMSD to run m0 (A):", summary["convergence"]["tag_pose_rmsd_to_run_m0_A"])
    print("tag centroid shift to run m0 (A):", summary["convergence"]["tag_centroid_shift_to_run_m0_A"])
    print("template hits:", {k: {c: [h["pdb_entry"] for h in v[c]] for c in v} for k, v in tpl.items()})


if __name__ == "__main__":
    main()
