#!/usr/bin/env python3
"""02_make_fig1_af3_native_vs_shuffled_10models.py — Figure 1: two-run, 10-model
AF3 comparison for Claude Conjecture #170 (native tag vs composition-matched
shuffled tag on the mature Aquimonas voraii socket A0A1G6YD17).

Panels (one point per model; models 0-4 of each job, paired by model index):
  A  ipTM (interface confidence; higher = better)
  B  tag pLDDT (C-alpha mean of the 13-residue tag; higher = better)
  C  cross-chain PAE minimum, A->B (Angstrom; lower = better)
  D  tag-socket backbone N/O atom pairs <= 3.5 A (H-bond proxy)
  E  socket contact residues <= 4.5 A from the tag (pocket size)
  F  tag pose deviation from the run's model 0 after socket (259 C-alpha)
     superposition (Angstrom; lower = more converged)

Reads results/af3_10model_table.csv, results/af3_summary.json and writes
figures/fig1_af3_native_vs_shuffled_10models.png (300 dpi) and .pdf.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

df = pd.read_csv(os.path.join(RES, "af3_10model_table.csv"))
summary = json.load(open(os.path.join(RES, "af3_summary.json")))

C_NAT = "#1B6C4B"
C_SHF = "#7B4FA0"
C_NAT_L = "#8FC7AE"
C_SHF_L = "#C3A8D8"

PANELS = [
    ("iptm", "A  Interface confidence (ipTM)", "ipTM", (0.30, 0.70), "{:.2f}", 2,
     "NAT 0.45–0.61 (mean 0.514) · SHF 0.39–0.50 (mean 0.462)\npaired Δ mean +0.052 · higher in 5/5 models · m0: 0.61 vs 0.50"),
    ("plddt_tag_ca_mean", "B  Tag pLDDT (Cα mean, 13 aa)", "pLDDT", (38, 70), "{:.2f}", 1,
     "NAT 49.33–63.39 (mean 54.19) · SHF 44.41–51.96 (mean 48.50)\npaired Δ mean +5.69 · higher in 5/5 models · still < 70 (low confidence)"),
    ("pae_min_A_to_B_A", "C  Cross-chain PAE minimum (A→B)", "PAE min (Å)", (2.5, 6.8), "{:.2f}", 1,
     "NAT 3.20–6.00 (mean 4.24) · SHF 5.30–5.60 (mean 5.38)\npaired Δ mean −1.14 Å · lower in 4/5 (NAT m4 = 6.00 Å is the exception)"),
    ("backbone_hbonds_3p5A", "D  Tag–socket backbone H-bond proxy", "N/O pairs ≤ 3.5 Å", (0, 12.6), "{:.0f}", 0,
     "NAT 5–9 (mean 6.6) · SHF 2–5 (mean 2.8)\npaired Δ mean +3.8 · higher in 5/5 models"),
    ("socket_contact_residues_4p5A", "E  Socket contact residues (≤ 4.5 Å)", "contact residues", (15, 34), "{:.0f}", 0,
     "NAT 22–31 (mean 26.2) · SHF 21–29 (mean 25.0)\nSHF vs NAT m0 pocket: 16–22 of 31 residues (51.6–71.0 %)"),
    ("tag_pose_rmsd_to_run_m0_A", "F  Tag pose deviation from run m0", "Cα RMSD after socket fit (Å)", (0, 32), "{:.1f}", 1,
     "NAT 0–23.8 Å · SHF 0–18.2 Å (after 259-Cα socket superposition)\nno run converges on a single tag pose (socket Cα RMSD 0.28–0.55 Å)"),
]


def paired_panel(ax, col, title, ylabel, ylim, fmt, nd, note):
    nat = df[df.run == "NAT"].sort_values("model")[col].astype(float).values
    shf = df[df.run == "SHF"].sort_values("model")[col].astype(float).values
    for i in range(5):
        ax.plot([i, i], [nat[i], shf[i]], color="#9AA5B1", lw=1.0, zorder=1)
    ax.scatter(np.arange(5) - 0.07, nat, s=42, color=C_NAT, edgecolors="white", linewidths=0.8, zorder=4, label="NAT (native tag, 17002)")
    ax.scatter(np.arange(5) + 0.07, shf, s=42, color=C_SHF, marker="D", edgecolors="white", linewidths=0.8, zorder=4,
               label="SHF (shuffled tag, 17003)")
    m_n, m_s = np.mean(nat), np.mean(shf)
    ax.hlines(m_n, -0.45, 4.45, color=C_NAT, ls="--", lw=1.0, alpha=0.75)
    ax.hlines(m_s, -0.45, 4.45, color=C_SHF, ls="--", lw=1.0, alpha=0.75)
    ax.text(4.48, m_n, f"mean {m_n:.{nd}f}", color=C_NAT, fontsize=6.2, va="center", ha="left")
    ax.text(4.48, m_s, f"mean {m_s:.{nd}f}", color=C_SHF, fontsize=6.2, va="center", ha="left")
    ax.set_xticks(range(5))
    ax.set_xticklabels([f"m{i}" for i in range(5)], fontsize=7.2)
    ax.set_xlim(-0.55, 5.55)
    ax.set_ylim(*ylim)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.4)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.grid(axis="y", alpha=0.18)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.text(0.012, 0.985, note, transform=ax.transAxes, va="top", ha="left", fontsize=6.3, color="#333333",
            bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#D5DAE0", alpha=0.9))


fig, axes = plt.subplots(2, 3, figsize=(13.2, 8.4))
for ax, (col, title, ylabel, ylim, fmt, nd, note) in zip(axes.ravel(), PANELS):
    paired_panel(ax, col, title, ylabel, ylim, fmt, nd, note)

handles, labels = axes[0, 0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper right", ncol=2, fontsize=7.4, frameon=False,
           bbox_to_anchor=(0.995, 0.965))

fig.suptitle("Figure 1 · Two-run, 10-model AlphaFold Server comparison — native tag VFADGFEGDAAVP vs composition-matched shuffled tag GAVDFAPFEDGVA\n"
             "on the mature Aquimonas voraii jelly-roll 'socket' A0A1G6YD17 (259 aa; 23–281) · Conjecture #170 · seeds 17002 / 17003 · 5 models each",
             fontsize=10.2, fontweight="bold", x=0.008, ha="left", y=0.995)
fig.text(0.008, 0.008,
         "One symbol per model (m0–m4 of a single seed per job — five models share one seed and are NOT independent biological replicates). "
         "Dashed line = run mean; grey connector links the same model index across runs (paired Δ = NAT − SHF).\n"
         "Recomputed from raw AF3 output by scripts/01_analyze_af3_10models.py: ipTM from summary_confidences; pLDDT = Cα mean (mmCIF B-factor); "
         "PAE(A→B) = min of the 259×13 token PAE block (full_data); contacts ≤ 4.5 Å heavy atom; H-bond proxy = backbone N/O ≤ 3.5 Å.",
         fontsize=6.3, color="#555555")
fig.tight_layout(rect=(0, 0.045, 1, 0.94))

out_png = os.path.join(FIG, "fig1_af3_native_vs_shuffled_10models.png")
out_pdf = os.path.join(FIG, "fig1_af3_native_vs_shuffled_10models.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)
