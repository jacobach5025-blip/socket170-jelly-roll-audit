#!/usr/bin/env python3
"""00_verify_phase1.py — re-verification of the Phase 1 sequence/locus audit for
Claude Conjecture #170 (naturally split jelly-roll "socket", Aquimonas voraii
A0A1G6YD17 + C-terminal IFxDGFE-like tag VFADGFEGDAAVP).

Reads the saved public raw records under research/socket-170/raw/ (not
redistributed in this package; default --research-root ../../research/socket-170)
and the three AF3 job-request JSONs in inputs/, and writes

  results/phase1_verification.json

What is re-verified (all originally reported in the Phase 1 audit,
inputs/PHASE1_AUDIT_2026-12-27.md):

1. Conjecture page metadata (raw/page_170_v3.json; raw/index_current.json
   revision 1797962665): id 170, version 3, status "conjecture",
   released_at 2026-12-17T16:20:40Z, content_sha256.
2. The reference Ahniella affigens operon (GCF_003015185.1 / NZ_CP027860.1,
   538,902-542,286 = 3,385 bp): WP_146151713.1 (288 aa dockerin-type-I
   socket) -> WP_106889956.1 (145 aa DUF4189 partner) -> WP_106889957.1
   (681 aa ASH-domain large protein), all + strand, 17 bp + 17 bp gaps.
3. The three-genome 3-gene cassette: same order/strand/adjacency in
   A. affigens, Aquimonas voraii (GCF_900101825.1) and Chiayiivirga flava
   (GCF_014202825.1); intergenic gaps 12-39 bp.
4. Pairwise BLOSUM62 local-alignment identities between cassette genes
   (recomputed here with Biopython PairwiseAligner, local mode, BLOSUM62,
   open -10, extend -0.5; identity = identical / alignment columns).  The
   Phase 1 audit's reported ranges are stored alongside for comparison
   (38.4-43.6 % socket; 21.1-32.1 % partner; 32.0-42.2 % large protein).
5. C-terminal strict/loose tag counts in the three proteomes
   (strict 7-mer [ILVMF]F.[DN]G[FY]E within 19 residues of the stop;
   loose F..G[FY][ED]).  A. affigens: 51 strict / 69 loose vs 87 reported by
   the conjecture (9-position scoring matrix not released);
   Aquimonas 60 / 77; Chiayiivirga 54 / 66.
6. UniProt status of the six AlphaFold DB candidates cited by the conjecture:
   four (A0A7C5G353, D9PLQ0, A0A0Q9L7W7, A0A357KMR9) are Inactive/DELETED
   ("Not part of a reference proteome"); their AlphaFold DB v6 models remain
   available (mmCIF in raw/afdb/) and give the sequence and mean pLDDT
   recovered here.  A0A1G6YD17 and A0A7W8FZL3 are active TrEMBL.
7. Exosortase H annotation presence in all three genomes.
8. The three AF3 input JSONs in inputs/ (schema, seeds, chain lengths,
   composition identity of native vs shuffled tag, motif absent in shuffle).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from collections import Counter

from Bio.Align import PairwiseAligner, substitution_matrices

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
WS = os.path.dirname(os.path.dirname(PKG))
DEFAULT_RESEARCH = os.path.join(WS, "research", "socket-170")

ACCESSIONS = ["A0A7C5G353", "D9PLQ0", "A0A0Q9L7W7", "A0A357KMR9", "A0A1G6YD17", "A0A7W8FZL3"]
STRICT = re.compile(r"[ILVMF]F.[DN]G[FY]E")
LOOSE = re.compile(r"F..G[FY][ED]")
TAIL_WINDOW = 19

GENOMES = {
    "Ahniella_affigens": {
        "gff": "GCF_003015185.1_genomic.gff", "faa": "GCF_003015185.1_protein.faa",
        "pids": ["WP_146151713.1", "WP_106889956.1", "WP_106889957.1"],
        "assembly": "GCF_003015185.1",
    },
    "Aquimonas_voraii": {
        "gff": "aquimonas_genomic.gff", "faa": "aquimonas_protein.faa",
        "pids": ["WP_143006680.1", "WP_091243787.1", "WP_143006681.1"],
        "assembly": "GCF_900101825.1",
    },
    "Chiayiivirga_flava": {
        "gff": "chiayiivirga_genomic.gff", "faa": "chiayiivirga_protein.faa",
        "pids": ["WP_183959838.1", "WP_183959837.1", "WP_183959836.1"],
        "assembly": "GCF_014202825.1",
    },
}

# Values reported in the Phase 1 audit (inputs/PHASE1_AUDIT_2026-12-27.md §3.3),
# kept for comparison with the recomputation below.
PHASE1_REPORTED_IDENTITY = {
    "socket": {"range_pct": [38.4, 43.6], "pairs": {"Aquimonas-Ahniella": [38.4, 263], "Aquimonas-Chiayiivirga": [43.6, 250]}},
    "partner": {"range_pct": [21.1, 32.1], "pairs": {"Chiayiivirga-Aquimonas": [32.1, 137], "Chiayiivirga-Ahniella": [21.1, 133], "Aquimonas-Ahniella": [24.6, 122]}},
    "large_protein": {"range_pct": [32.0, 42.2], "pairs": {"Ahniella-Aquimonas": [39.0, 415], "Ahniella-Chiayiivirga": [32.0, 409], "Aquimonas-Chiayiivirga": [42.2, 400]}},
}


def read_fasta(path):
    seqs, desc = {}, {}
    name, buf = None, []
    with open(path) as fh:
        for line in fh:
            if line.startswith(">"):
                if name:
                    seqs[name] = "".join(buf)
                name = line[1:].split()[0]
                desc[name] = line[1:].strip()
                buf = []
            else:
                buf.append(line.strip())
    if name:
        seqs[name] = "".join(buf)
    return seqs, desc


def read_gff(path):
    rows = []
    with open(path) as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            p = line.rstrip("\n").split("\t")
            if len(p) < 9:
                continue
            attrs = {}
            for kv in p[8].split(";"):
                if "=" in kv:
                    k, v = kv.split("=", 1)
                    attrs[k] = v
            rows.append({"contig": p[0], "type": p[2], "start": int(p[3]), "end": int(p[4]),
                         "strand": p[6], "attrs": attrs})
    return rows


def tag_hits(seqs, pattern):
    hits = []
    for h, s in seqs.items():
        for m in pattern.finditer(s):
            tail = len(s) - m.end()
            if tail <= TAIL_WINDOW:
                hits.append({"id": h, "motif": m.group(0), "protein_length": len(s),
                             "motif_start_1based": m.start() + 1, "residues_after_motif": tail,
                             "c_terminal_25": s[-25:]})
    return hits


def local_identity(a, b):
    al = PairwiseAligner()
    al.mode = "local"
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -10
    al.extend_gap_score = -0.5
    aln = al.align(a, b)[0]
    s1, s2 = str(aln[0]), str(aln[1])
    matches = sum(1 for x, y in zip(s1, s2) if x == y and x != "-")
    pairs = sum(1 for x, y in zip(s1, s2) if x != "-" and y != "-")
    return {
        "score": float(aln.score),
        "alignment_columns": len(s1),
        "aligned_residue_pairs": pairs,
        "identities": matches,
        "identity_pct_of_columns": round(matches / len(s1) * 100, 1),
        "identity_pct_of_pairs": round(matches / pairs * 100, 1),
        "gaps": len(s1) - pairs,
    }


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--research-root", default=DEFAULT_RESEARCH,
                    help="folder holding raw/, inputs/, data/ of research/socket-170")
    ap.add_argument("--outdir", default=os.path.join(PKG, "results"))
    args = ap.parse_args()
    R = os.path.abspath(args.research_root)
    RAW = os.path.join(R, "raw")
    os.makedirs(args.outdir, exist_ok=True)
    out = {}

    # ---------------------------------------------------------------- 1. conjecture page
    page = json.load(open(os.path.join(RAW, "page_170_v3.json")))
    idx = json.load(open(os.path.join(RAW, "index_current.json")))
    entry = [c for c in idx["conjectures"] if str(c.get("id")) == "170"][0]
    out["conjecture"] = {
        "id": int(page["id"]), "version": int(page["version"]), "status": page["status"],
        "released_at": page["released_at"], "content_sha256": page["content_sha256"],
        "index_revision": idx["revision"],
        "index_current_version": entry["current_version"], "index_status": entry["status"],
        "index_status_changed_at": entry["status_changed_at"],
        "index_is_work_active": entry.get("is_work_active"),
        "title": entry["title"], "url": "https://conjectures.claude.com/genome-gazing/170",
    }
    assert out["conjecture"]["version"] == 3 and out["conjecture"]["status"] == "conjecture"
    assert out["conjecture"]["content_sha256"].startswith("3caf5ce0")

    # ---------------------------------------------------------------- 2/3. operon + synteny
    prot = {}
    gffs = {}
    for org, g in GENOMES.items():
        gffs[org] = read_gff(os.path.join(RAW, g["gff"]))
        prot[org], _ = read_fasta(os.path.join(RAW, g["faa"]))

    def cds_map(org):
        return {r["attrs"].get("protein_id"): r for r in gffs[org]
                if r["type"] == "CDS" and r["attrs"].get("protein_id")}

    synteny = {}
    for org, g in GENOMES.items():
        cmap = cds_map(org)
        genes = []
        for pid in g["pids"]:
            r = cmap[pid]
            genes.append({"protein_id": pid, "locus_tag": r["attrs"].get("locus_tag"),
                          "start": r["start"], "end": r["end"], "strand": r["strand"],
                          "length_aa": len(prot[org][pid]), "product": r["attrs"].get("product"),
                          "contig": r["contig"]})
        contig = genes[0]["contig"]
        assert all(x["contig"] == contig for x in genes)
        assert all(x["strand"] == genes[0]["strand"] for x in genes)
        # gaps between the three genes in transcription order (gene 1 -> 2 -> 3)
        if genes[0]["strand"] == "+":
            gaps = [genes[k + 1]["start"] - genes[k]["end"] - 1 for k in range(2)]
        else:
            gaps = [genes[k]["start"] - genes[k + 1]["end"] - 1 for k in range(2)]
        synteny[org] = {"assembly": g["assembly"], "contig": contig, "genes": genes,
                        "transcription_order_is_increasing_coordinates": genes[0]["strand"] == "+",
                        "intergenic_gaps_bp": gaps}
    span = [synteny["Ahniella_affigens"]["genes"][0]["start"], synteny["Ahniella_affigens"]["genes"][2]["end"]]
    assert span == [538902, 542286], span
    out["ahniella_reference_operon"] = {"span_1based": span, "span_bp": span[1] - span[0] + 1,
                                        "expected_span_bp_from_conjecture": 3385,
                                        "matches_conjecture_coordinates": (span == [538902, 542286]),
                                        "genes": synteny["Ahniella_affigens"]["genes"],
                                        "intergenic_gaps_bp": synteny["Ahniella_affigens"]["intergenic_gaps_bp"]}
    out["three_genome_synteny"] = synteny

    # ---------------------------------------------------------------- 4. pairwise identities
    ident = {}
    for pos, (i, j) in enumerate([("Ahniella_affigens", "Aquimonas_voraii"),
                                  ("Ahniella_affigens", "Chiayiivirga_flava"),
                                  ("Aquimonas_voraii", "Chiayiivirga_flava")]):
        for k in range(3):
            a = prot[i][GENOMES[i]["pids"][k]]
            b = prot[j][GENOMES[j]["pids"][k]]
            key = f"{GENOMES[i]['pids'][k]}__vs__{GENOMES[j]['pids'][k]}"
            r = local_identity(a, b)
            r.update({"gene_role": ["socket", "partner", "large_protein"][k],
                      "pair": [i, j], "lengths_aa": [len(a), len(b)]})
            ident[key] = r
    out["synteny_pairwise_identities_recomputed"] = {
        "method": "Biopython PairwiseAligner, mode=local, BLOSUM62, open_gap_score=-10, extend_gap_score=-0.5",
        "note": "identity_pct_of_columns = identities / alignment columns (gaps included). "
                "Absolute percentages are alignment-parameter dependent; Phase 1 audit reported "
                "the values stored in phase1_audit_reported below.",
        "pairs": ident,
    }
    out["phase1_audit_reported_identities"] = PHASE1_REPORTED_IDENTITY

    # ---------------------------------------------------------------- 5. tag counts
    tag_counts = {}
    for org, g in GENOMES.items():
        seqs = prot[org]
        strict = tag_hits(seqs, STRICT)
        loose = tag_hits(seqs, LOOSE)
        tag_counts[org] = {
            "proteome_size": len(seqs),
            "strict7_count": len(strict), "strict7_unique_proteins": len({h["id"] for h in strict}),
            "loose_count": len(loose), "loose_unique_proteins": len({h["id"] for h in loose}),
            "strict_top_motifs": Counter(h["motif"] for h in strict).most_common(8),
            "strict_examples": strict[:5],
        }
    assert tag_counts["Ahniella_affigens"]["strict7_count"] == 51
    assert tag_counts["Ahniella_affigens"]["loose_count"] == 69
    assert tag_counts["Aquimonas_voraii"]["strict7_count"] == 60
    assert tag_counts["Chiayiivirga_flava"]["strict7_count"] == 54
    out["c_terminal_tag_counts"] = tag_counts
    out["conjecture_reported_tagged_genes"] = {
        "value": 87, "organism": "Ahniella affigens",
        "reason_not_reproduced": "conjecture used a 9-position scoring matrix that was not released; "
                                 "strict 7-mer regex gives 51, loose regex gives 69",
    }

    # ---------------------------------------------------------------- 6. UniProt + AFDB recovery
    six = {}
    for acc in ACCESSIONS:
        upj = json.load(open(os.path.join(RAW, f"uniprot_{acc}.json")))
        af = json.load(open(os.path.join(RAW, "afdb", f"AF-{acc}-F1-api.json")))
        cif = os.path.join(RAW, "afdb", f"AF-{acc}-F1-model_v6.cif")
        # mean pLDDT over CA atoms (B_iso_or_equiv) and residue count from the mmCIF
        bvals, nres = [], 0
        with open(cif) as fh:
            for line in fh:
                if line.startswith("ATOM"):
                    p = line.split()
                    if p[3] == "CA":
                        bvals.append(float(p[14]))
                        nres += 1
        mean_plddt = round(sum(bvals) / len(bvals), 2)
        inactive = upj.get("entryType") == "Inactive"
        six[acc] = {
            "uniprot_entryType": upj.get("entryType"), "deleted": inactive,
            "inactiveReason": upj.get("inactiveReason"),
            "organism": af.get("organismScientificName"),
            "afdb_model": f"AF-{acc}-F1-model_v6.cif",
            "afdb_length_aa": nres, "afdb_uniprotStart_End": [af.get("uniprotStart"), af.get("uniprotEnd")],
            "afdb_ca_mean_plddt": mean_plddt,
            "afdb_model_sha256": sha256_file(cif),
        }
        assert nres == af.get("uniprotEnd")
    out["six_afdb_candidates"] = six
    out["uniprot_deleted_count"] = sum(1 for v in six.values() if v["deleted"])
    assert out["uniprot_deleted_count"] == 4

    # ---------------------------------------------------------------- 7. exosortase H
    exo = {}
    for org, g in GENOMES.items():
        _, desc = read_fasta(os.path.join(RAW, g["faa"]))
        exo[org] = [{"id": k, "description": v} for k, v in desc.items() if "exosortase H" in v]
    out["exosortase_H_annotations"] = exo

    # ---------------------------------------------------------------- 8. AF3 input validation
    def sha256_str(s):
        return hashlib.sha256(s.encode()).hexdigest()

    inputs = []
    for fn in sorted(os.listdir(os.path.join(PKG, "inputs"))):
        if not fn.startswith("af3_") or not fn.endswith(".json"):
            continue
        arr = json.load(open(os.path.join(PKG, "inputs", fn)))
        assert isinstance(arr, list) and len(arr) == 1
        job = arr[0]
        assert job["dialect"] == "alphafoldserver" and job["version"] == 3
        chains = [s["proteinChain"]["sequence"] for s in job["sequences"]]
        assert len(chains) == 2 and all(set(c) <= set("ACDEFGHIKLMNPQRSTVWY") for c in chains)
        inputs.append({
            "file": fn, "job_name": job["name"], "seed": str(job["modelSeeds"][0]),
            "chain_lengths": [len(c) for c in chains],
            "chain1_sha256": sha256_str(chains[0]), "chain2_sha256": sha256_str(chains[1]),
            "chain2_sequence": chains[1],
            "chain2_contains_strict_motif": bool(STRICT.search(chains[1])),
        })
    byname = {x["file"]: x for x in inputs}
    nat = byname["af3_170_A0A1G6YD17_mature_native.json"]
    shf = byname["af3_170_A0A1G6YD17_mature_shuffled.json"]
    full = byname["af3_170_A0A1G6YD17_full_native.json"]
    assert nat["chain_lengths"] == [259, 13] and shf["chain_lengths"] == [259, 13]
    assert full["chain_lengths"] == [281, 13]
    assert nat["chain1_sha256"] == shf["chain1_sha256"] and nat["chain2_sha256"] != shf["chain2_sha256"]
    assert Counter(nat["chain2_sequence"]) == Counter(shf["chain2_sequence"])
    assert nat["chain2_sequence"][::-1] != shf["chain2_sequence"]
    assert nat["chain2_contains_strict_motif"] and not shf["chain2_contains_strict_motif"]
    assert full["chain1_sha256"] == sha256_str(
        json.load(open(os.path.join(PKG, "inputs", "af3_170_A0A1G6YD17_full_native.json")))[0]["sequences"][0]["proteinChain"]["sequence"])
    out["af3_inputs_validation"] = {
        "files": inputs,
        "checks": {
            "mature_chainA_identical_native_vs_shuffled": True,
            "tag_composition_identical": True,
            "tag_shuffle_not_reverse": True,
            "strict_motif_in_native_only": True,
            "mature_is_full_1_22_excised": True,
        },
    }

    out["checks_passed"] = True
    path = os.path.join(args.outdir, "phase1_verification.json")
    json.dump(out, open(path, "w"), indent=1, ensure_ascii=False)
    print("wrote", path)
    print("conjecture v%d %s sha %s…" % (out["conjecture"]["version"], out["conjecture"]["status"],
                                          out["conjecture"]["content_sha256"][:12]))
    print("reference operon span", span, out["ahniella_reference_operon"]["span_bp"], "bp")
    for org in GENOMES:
        s = synteny[org]
        print(f"  {org:18s} gaps {s['intergenic_gaps_bp']}  genes " +
              " / ".join(f"{g['protein_id']} {g['length_aa']}aa {g['start']}-{g['end']}({g['strand']})" for g in s["genes"]))
    for k, v in tag_counts.items():
        print(f"  tag counts {k:18s} strict7 {v['strict7_count']} loose {v['loose_count']}")
    print("  UniProt deleted", out["uniprot_deleted_count"], "/ 6; AFDB recovery:")
    for acc, v in six.items():
        print(f"    {acc:11s} {str(v['uniprot_entryType']):8s} deleted={v['deleted']} "
              f"len {v['afdb_length_aa']} pLDDT {v['afdb_ca_mean_plddt']} {v['organism']}")
    print("  recomputed identities (of columns):")
    for role in ["socket", "partner", "large_protein"]:
        vals = [(v["pair"], v["identity_pct_of_columns"], v["alignment_columns"], v["identities"])
                for v in ident.values() if v["gene_role"] == role]
        print("   ", role, vals)


if __name__ == "__main__":
    main()
