#!/usr/bin/env python3
"""03_make_fig2_pocket_overlap_and_contacts.py — Figure 2: pocket-contact
overlap between the native-tag models (NAT) and composition-matched shuffled-tag
models (SHF) for the mature Aquimonas voraii socket A0A1G6YD17 (#170).

Panels
  A  5x5 heat map: |pocket(NAT_i) & pocket(SHF_j)| as % of the NAT_i pocket
     (annotated with residue count), rows NAT i = m0..m4, cols SHF j = m0..m4.
  B  Shuffled models vs the NAT m0 reference pocket (31 residues): 16-22 shared
     (51.6-71.0 %), compared with the within-native range of the other NAT
     models (19, 22, 19, 22 -> 61.3-71.0 %).
  C  Per-residue contact frequency (0-5 models) along the mature socket
     sequence (mature numbering 1-259; full-length UniProt numbering = +22):
     NAT up (green), SHF down (purple).  The same three surface segments carry
     the contacts in both runs.

Reads results/af3_10model_table.csv and results/af3_summary.json; writes
figures/fig2_pocket_overlap_and_contacts.png (300 dpi) and .pdf.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

df = pd.read_csv(os.path.join(RES, "af3_10model_table.csv"))
tab = json.load(open(os.path.join(RES, "af3_10model_table.json")))
summary = json.load(open(os.path.join(RES, "af3_summary.json")))

C_NAT = "#1B6C4B"
C_SHF = "#7B4FA0"
C_NAT_L = "#A9D3BF"
C_SHF_L = "#CDB6DF"

ov_count = np.array(tab["pocket_overlap_matrices"]["NAT_x_SHF_count"])
ov_pct = np.array(tab["pocket_overlap_matrices"]["NAT_x_SHF_fraction_of_NAT_i_pct"])
nat_pocket_sizes = [len(m["socket_contact_residue_list_mature"]) for m in tab["models"] if m["run"] == "NAT"]
shf_pocket_sizes = [len(m["socket_contact_residue_list_mature"]) for m in tab["models"] if m["run"] == "SHF"]

fig = plt.figure(figsize=(13.4, 10.4))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.05], width_ratios=[1.08, 1.0], hspace=0.42, wspace=0.24)
axA = fig.add_subplot(gs[0, 0])
axB = fig.add_subplot(gs[0, 1])
axC = fig.add_subplot(gs[1, :])

# ---------------- A: 5x5 heat map
cmap = LinearSegmentedColormap.from_list("ov", ["#FBF3E4", "#F3C98B", "#D97B4A", "#8E3B2F"])
im = axA.imshow(ov_pct, cmap=cmap, vmin=45, vmax=100, aspect="auto")
for i in range(5):
    for j in range(5):
        val = ov_pct[i, j]
        col = "white" if val >= 78 else "#2A211B"
        axA.text(j, i, f"{ov_count[i, j]}\n{val:.1f}%", ha="center", va="center", fontsize=7.6, color=col, fontweight="bold")
axA.set_xticks(range(5))
axA.set_xticklabels([f"SHF m{j}" for j in range(5)], fontsize=7.6)
axA.set_yticks(range(5))
axA.set_yticklabels([f"NAT m{i}  ({nat_pocket_sizes[i]} res)" for i in range(5)], fontsize=7.6)
axA.set_title("A  Pocket overlap matrix — NAT_i (rows) × SHF_j (cols)\ncell = shared residues / % of the NAT_i pocket", loc="left",
              fontweight="bold", fontsize=9.4)
cb = fig.colorbar(im, ax=axA, fraction=0.046, pad=0.02)
cb.set_label("% of NAT_i pocket shared with SHF_j", fontsize=7.2)
cb.ax.tick_params(labelsize=6.8)
axA.text(0.0, -0.165,
         "Diagonal (NAT m0 × SHF m0–m4): 18, 21, 22, 22, 16 of 31 = 58.1, 67.7, 71.0, 71.0, 51.6 % (range 51.6–71.0 %).\n"
         "Jaccard index 0.444–0.808 across all 25 cells; the five SHF pockets hold 21–29 residues.",
         transform=axA.transAxes, fontsize=6.8, color="#333333", va="top")

# ---------------- B: SHF vs NAT m0 reference pocket
ref_size = nat_pocket_sizes[0]
shf_ov = np.array([r["pocket_overlap_vs_nat_m0_count"] for r in
                   [m for m in tab["models"] if m["run"] == "SHF"]], dtype=float)
shf_pct = shf_ov / ref_size * 100
nat_other_ov = np.array([r["pocket_overlap_vs_nat_m0_count"] for r in
                         [m for m in tab["models"] if m["run"] == "NAT" and m["model"] > 0]], dtype=float)
nat_other_pct = nat_other_ov / ref_size * 100
x = np.arange(5)
axB.axhspan(nat_other_pct.min(), nat_other_pct.max(), color=C_NAT_L, alpha=0.55, lw=0,
            label=f"within-NAT variation (m1–m4): {nat_other_pct.min():.1f}–{nat_other_pct.max():.1f} %")
bars = axB.bar(x, shf_pct, width=0.62, color=C_SHF, edgecolor="white", linewidth=0.8, zorder=3,
               label="SHF model vs NAT m0 pocket")
for i, (n, p) in enumerate(zip(shf_ov, shf_pct)):
    axB.text(i, p + 1.5, f"{int(n)}/31\n{p:.1f}%", ha="center", va="bottom", fontsize=7.0, color="#3A2A45")
axB.axhline(100, color="#888888", ls=":", lw=0.9)
axB.text(4.42, 101, "NAT m0 = 31/31 (100 %)", ha="right", va="bottom", fontsize=6.6, color="#666666")
axB.set_xticks(x)
axB.set_xticklabels([f"SHF m{i}  ({shf_pocket_sizes[i]} res)" for i in range(5)], fontsize=7.4)
axB.set_ylim(0, 118)
axB.set_ylabel("shared with NAT m0 pocket (% of 31)", fontsize=8.0)
axB.set_title("B  Shuffled-tag pocket overlap vs NAT m0 reference\n16–22 of 31 residues shared = 51.6–71.0 %", loc="left",
              fontweight="bold", fontsize=9.4)
axB.grid(axis="y", alpha=0.18)
for s in ("top", "right"):
    axB.spines[s].set_visible(False)
axB.legend(fontsize=6.6, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, frameon=False)
axB.text(0.012, 0.975,
         "The shuffled tag contacts the same socket surface patch as the native tag;\nits overlap is only modestly below the native-to-native overlap (61.3–71.0 %).",
         transform=axB.transAxes, va="top", fontsize=6.8, color="#333333",
         bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#D5DAE0", alpha=0.9))

# ---------------- C: per-residue contact frequency along the sequence
freq_nat = {int(k): v for k, v in tab["consensus_pockets"]["contact_frequency_mature_NAT"].items()}
freq_shf = {int(k): v for k, v in tab["consensus_pockets"]["contact_frequency_mature_SHF"].items()}
res = np.arange(1, 260)
fn = np.array([freq_nat.get(int(r), 0) for r in res])
fs = np.array([freq_shf.get(int(r), 0) for r in res])
# segments (mature numbering) highlighted
segments = [(1, 9, "N-term (full 23–31)"), (20, 61, "central loop cluster (full 42–83)"),
            (159, 180, "C-flank (full 181–202)")]
cols = ["#E8F1EC", "#F4F7FA"]
for k, (a, b, lab) in enumerate(segments):
    axC.axvspan(a - 0.5, b + 0.5, color=cols[k % 2], lw=0, zorder=0)
axC.vlines(res - 0.12, 0, fn, color=C_NAT, lw=1.4, zorder=3)
axC.vlines(res + 0.12, 0, -fs, color=C_SHF, lw=1.4, zorder=3)
axC.scatter(res - 0.12, fn, s=9, color=C_NAT, zorder=4)
axC.scatter(res + 0.12, -fs, s=9, color=C_SHF, zorder=4)
axC.axhline(0, color="#555555", lw=0.8)
axC.set_xlim(0, 260)
axC.set_ylim(-6.2, 8.8)
axC.set_yticks([-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5])
axC.set_yticklabels(["5", "4", "3", "2", "1", "0", "1", "2", "3", "4", "5"], fontsize=7.0)
axC.set_xlabel("mature socket residue index (1–259; full-length UniProt A0A1G6YD17 = +22)", fontsize=8.0)
axC.set_ylabel("models contacting residue (of 5)\n← SHF   |   NAT →", fontsize=7.8)
axC.set_title("C  Per-residue contact frequency along the socket — contacts concentrate in the same regions in NAT (up) and SHF (down)", loc="left",
              fontweight="bold", fontsize=9.4)
axC.grid(axis="y", alpha=0.15)
for s in ("top", "right"):
    axC.spines[s].set_visible(False)
for k, (a, b, lab) in enumerate(segments):
    xpos = (a + b) / 2
    if a == 1:
        axC.text(1, 8.55, lab, ha="left", va="top", fontsize=6.5, color="#4A5568")
    elif a == 159:
        axC.text(xpos, 8.55, lab, ha="center", va="top", fontsize=6.5, color="#4A5568")
    else:
        axC.text(xpos, 7.55, lab, ha="center", va="top", fontsize=6.5, color="#4A5568")
axC.text(0.995, 0.03,
         "Consensus (≥3/5 models): NAT 28 residues, SHF 25 residues; 24 of the 25 SHF consensus residues are also in the NAT consensus.\n"
         "NAT m0 pocket = 31 residues (full-length: 23–30, 42–47, 51–53, 61–64, 72–80, 182, 194–201).",
         transform=axC.transAxes, ha="right", va="bottom", fontsize=6.6, color="#333333",
         bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#D5DAE0", alpha=0.9))

fig.suptitle("Figure 2 · Pocket contacts and overlap — native tag vs shuffled tag on the mature Aquimonas voraii socket A0A1G6YD17\nConjecture #170 · AF3 seeds 17002 / 17003 (NAT = native tag VFADGFEGDAAVP; SHF = composition-matched shuffled tag GAVDFAPFEDGVA)",
             fontsize=10.2, fontweight="bold", x=0.008, ha="left", y=0.995)
fig.text(0.008, 0.006,
         "Contact = socket (chain A) residue with at least one heavy atom ≤ 4.5 Å from the 13-residue tag (chain B), recomputed from the AF3 mmCIF models by scripts/01_analyze_af3_10models.py. "
         "Five models per job share one seed (not independent replicates).\n"
         "Pocket overlap does not imply a specific pose: tag Cα pose RMSD after socket superposition is 7.0–22.0 Å between NAT and SHF models (Figure 1F; results/af3_summary.json).",
         fontsize=6.3, color="#555555")
fig.subplots_adjust(left=0.075, right=0.985, top=0.895, bottom=0.065)

out_png = os.path.join(FIG, "fig2_pocket_overlap_and_contacts.png")
out_pdf = os.path.join(FIG, "fig2_pocket_overlap_and_contacts.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)
