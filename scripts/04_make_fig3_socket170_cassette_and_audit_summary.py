#!/usr/bin/env python3
"""04_make_fig3_socket170_cassette_and_audit_summary.py — Figure 3: Phase 1
audit summary for Claude Conjecture #170.

Panels
  A  Three-genome 3-gene cassette (socket -> DUF4189 partner -> large ASH-domain
     protein) drawn in transcription direction: Ahniella affigens
     (GCF_003015185.1), Aquimonas voraii (GCF_900101825.1) and Chiayiivirga
     flava (GCF_014202825.1), with coordinates, lengths and intergenic gaps.
  B  UniProt status and AlphaFold DB v6 recovery of the six candidates cited
     by the conjecture: 4/6 UniProt entries are Inactive/DELETED
     ("Not part of a reference proteome"); the AlphaFold DB mmCIF still serves
     all six models (mean C-alpha pLDDT shown).
  C  Reproducibility of the conjecture's "87 tagged genes" for A. affigens:
     reported 87 vs strict 7-mer 51 vs loose regex 69 (the conjecture's
     9-position scoring matrix was not released).  Aquimonas and Chiayiivirga
     strict/loose counts shown for context.

Reads results/phase1_verification.json; writes
figures/fig3_socket170_cassette_and_audit_summary.png (300 dpi) and .pdf.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

v = json.load(open(os.path.join(RES, "phase1_verification.json")))
syn = v["three_genome_synteny"]

C_SOCKET = "#1B6C4B"
C_PARTNER = "#2C6E9B"
C_THIRD = "#C0662E"
C_DEL = "#B5483F"
C_ACT = "#2E7D5B"

fig = plt.figure(figsize=(13.8, 11.2))
gs = fig.add_gridspec(2, 2, height_ratios=[1.02, 1.0], width_ratios=[1.28, 1.0], hspace=0.46, wspace=0.30)
axA = fig.add_subplot(gs[0, :])
axB = fig.add_subplot(gs[1, 0])
axC = fig.add_subplot(gs[1, 1])

# ------------------------------------------------------------------ A: synteny
order = ["Ahniella_affigens", "Aquimonas_voraii", "Chiayiivirga_flava"]
nice = {"Ahniella_affigens": "Ahniella affigens\nGCF_003015185.1",
        "Aquimonas_voraii": "Aquimonas voraii\nGCF_900101825.1",
        "Chiayiivirga_flava": "Chiayiivirga flava\nGCF_014202825.1"}
role_col = [C_SOCKET, C_PARTNER, C_THIRD]
role_lab = ["socket (dockerin type I domain)", "DUF4189 partner / cohesin-like", "large ASH-domain protein"]
ypos = {"Ahniella_affigens": 2.55, "Aquimonas_voraii": 1.55, "Chiayiivirga_flava": 0.55}
for org in order:
    s = syn[org]
    genes = s["genes"]
    gaps = s["intergenic_gaps_bp"]
    strand = genes[0]["strand"]
    L = [g["length_aa"] for g in genes]
    x0 = 0.0
    y = ypos[org]
    h = 0.42
    for k, g in enumerate(genes):
        color = role_col[k]
        axA.add_patch(FancyBboxPatch((x0, y - h / 2), L[k], h,
                                     boxstyle="round,pad=0,rounding_size=0.6",
                                     facecolor=color, edgecolor="white", linewidth=0.8, alpha=0.92))
        axA.annotate("", xy=(x0 + L[k] + 1.6, y), xytext=(x0 + L[k] - 1.2, y),
                     arrowprops=dict(arrowstyle="-|>", color=color, lw=2.0))
        if L[k] >= 200:
            axA.text(x0 + L[k] / 2, y + 0.06, f"{g['protein_id']}  ·  {L[k]} aa", ha="center", va="center",
                     fontsize=6.8 if org != "Chiayiivirga_flava" else 6.4, color="white", fontweight="bold")
            axA.text(x0 + L[k] / 2, y - 0.13, f"{g['start']:,}–{g['end']:,} ({g['strand']})", ha="center", va="center",
                     fontsize=6.1, color="white")
        else:
            axA.text(x0 + L[k] / 2, y + h / 2 + 0.07, f"{g['protein_id']} · {L[k]} aa",
                     ha="center", va="bottom", fontsize=6.1, color="#333333")
            axA.text(x0 + L[k] / 2, y, f"{g['start']:,}–{g['end']:,} ({g['strand']})", ha="center", va="center",
                     fontsize=5.7, color="white")
        if k < 2:
            gx = x0 + L[k] + gaps[k] / 2
            axA.text(gx, y - h / 2 - 0.09, f"{gaps[k]} bp", ha="center", va="top", fontsize=6.2, color="#555555")
        x0 = x0 + L[k] + (gaps[k] if k < 2 else 0)
    axA.text(-12, y, nice[org], ha="right", va="center", fontsize=8.0, fontweight="bold", color="#1B2A41")
    if strand == "-":
        axA.text(x0 + 16, y, "minus strand\n(shown 5′→3′ in\n transcription direction)", ha="left", va="center",
                 fontsize=5.9, color="#555555")
axA.set_xlim(-250, 1230)
axA.set_ylim(-0.2, 3.45)
axA.set_yticks([])
axA.set_xticks([0, 200, 400, 600, 800, 1000])
axA.set_xlabel("gene blocks to scale (amino-acid length units); intergenic gaps annotated in bp", fontsize=7.6)
axA.set_title("A  Three-genome 3-gene cassette — socket → DUF4189 partner → large ASH-domain protein (same order and orientation)",
              loc="left", fontweight="bold", fontsize=9.4, pad=16)
for s in ("left", "right", "top"):
    axA.spines[s].set_visible(False)
handles = [plt.Rectangle((0, 0), 1, 1, color=role_col[k]) for k in range(3)]
axA.legend(handles, role_lab, loc="upper right", ncol=3, fontsize=6.5, frameon=False, bbox_to_anchor=(1.0, 1.0))
axA.text(0.0, -0.175,
         "Intergenic gaps (transcription order): A. affigens 17 + 17 bp; A. voraii 19 + 39 bp; C. flava 23 + 25 bp.  Pairwise BLOSUM62 local-alignment identity (this re-analysis, % of alignment columns): "
         "socket 34.6–41.8 %, partner 20.6–29.4 %, large protein 23.4–38.3 %.\n"
         "The Phase 1 audit reported 38.4–43.6 %, 21.1–32.1 % and 32.0–42.2 % (different local-alignment gap settings); absolute percentages are alignment-parameter dependent, but every pair is homologous.",
         transform=axA.transAxes, fontsize=6.4, color="#333333", va="top")

# ------------------------------------------------------------------ B: UniProt / AFDB
six = v["six_afdb_candidates"]
accs = ["A0A7C5G353", "D9PLQ0", "A0A0Q9L7W7", "A0A357KMR9", "A0A1G6YD17", "A0A7W8FZL3"]
ys = list(range(len(accs)))[::-1]
for y, acc in zip(ys, accs):
    r = six[acc]
    col = C_DEL if r["deleted"] else C_ACT
    val = r["afdb_ca_mean_plddt"]
    axB.barh(y, val, height=0.64, color=col, alpha=0.9, edgecolor="white")
    axB.text(1.2, y, f"{acc}  ·  {r['afdb_length_aa']} aa", va="center", ha="left",
             fontsize=6.8, color="white", fontweight="bold")
    axB.text(val + 1.2, y, f"{val:.1f}", va="center", ha="left", fontsize=7.2, color="#222222", fontweight="bold")
axB.axvline(70, color="#666666", ls="--", lw=0.9)
axB.text(70.8, 5.58, "pLDDT 70", fontsize=6.1, color="#555555")
axB.set_xlim(0, 100)
axB.set_ylim(-0.65, 5.65)
axB.set_yticks(ys)
axB.set_yticklabels(
    [f"{six[a]['organism']}\n" + ("UniProt DELETED → AFDB v6" if six[a]['deleted'] else "UniProt active (TrEMBL)")
     for a in accs], fontsize=6.3)
axB.set_xlabel("AlphaFold DB v6 model — mean Cα pLDDT", fontsize=7.8)
axB.set_title("B  Six conjecture candidates — 4/6 UniProt entries DELETED, recovered from AlphaFold DB v6", loc="left",
              fontweight="bold", fontsize=9.2)
axB.grid(axis="x", alpha=0.18)
for s in ("top", "right"):
    axB.spines[s].set_visible(False)
hdel = plt.Rectangle((0, 0), 1, 1, color=C_DEL)
hact = plt.Rectangle((0, 0), 1, 1, color=C_ACT)
axB.legend([hdel, hact], ["UniProt Inactive/DELETED (AFDB v6 model recovered)", "UniProt active (TrEMBL)"],
           fontsize=6.2, loc="lower right", frameon=True, framealpha=0.92)
axB.text(0.0, -0.23,
         "UniProt status (2026-12-27): Inactive — DELETED (\"Not part of a reference proteome\") for the four red entries.\n"
         "AlphaFold DB still serves AF-<acc>-F1-model_v6.cif for all six; sequence and pLDDT recovered from the mmCIF.",
         transform=axB.transAxes, fontsize=6.3, color="#333333", va="top")

# ------------------------------------------------------------------ C: 87 vs 51/69
tc = v["c_terminal_tag_counts"]
genomes = ["Ahniella_affigens", "Aquimonas_voraii", "Chiayiivirga_flava"]
short = ["A. affigens\n(conjecture: 87)", "A. voraii", "C. flava"]
strict = [tc[g]["strict7_count"] for g in genomes]
loose = [tc[g]["loose_count"] for g in genomes]
x = [0, 1, 2]
w = 0.33
axC.bar([0 - w / 2 - 0.06], [87], width=w, color=C_DEL, alpha=0.88, edgecolor="white", label="conjecture reported (A. affigens)")
axC.bar([i - w / 2 for i in x], strict, width=w, color="#3E6A8A", edgecolor="white", label="strict 7-mer [ILVMF]F.[DN]G[FY]E")
axC.bar([i + w / 2 for i in x], loose, width=w, color="#A9C0D3", edgecolor="white", label="loose F..G[FY][ED]")
for i in range(3):
    axC.text(i - w / 2, strict[i] + 1.5, str(strict[i]), ha="center", va="bottom", fontsize=7.2, color="#1B2A41", fontweight="bold")
    axC.text(i + w / 2, loose[i] + 1.5, str(loose[i]), ha="center", va="bottom", fontsize=7.2, color="#1B2A41")
axC.text(0 - w / 2 - 0.06, 87 + 1.5, "87", ha="center", va="bottom", fontsize=7.8, color=C_DEL, fontweight="bold")
axC.set_xticks(x)
axC.set_xticklabels(short, fontsize=7.2)
axC.set_xlim(-0.55, 2.55)
axC.set_ylim(0, 132)
axC.set_yticks([0, 20, 40, 60, 80, 100])
axC.set_ylabel("C-terminal tag hits (≤ 19 residues of stop)", fontsize=7.8)
axC.set_title("C  \"87 tagged genes\" not reproduced — 51 strict / 69 loose", loc="left",
              fontweight="bold", fontsize=9.2)
axC.grid(axis="y", alpha=0.18)
for s in ("top", "right"):
    axC.spines[s].set_visible(False)
axC.legend(fontsize=6.1, loc="upper right", frameon=True, framealpha=0.92)
axC.text(0.0, -0.23,
         "The conjecture's 9-position scoring matrix was not released → 87 cannot be reproduced exactly\n"
         "(reproducibility gap, not proven error). Strict / loose: A. affigens 51 / 69, A. voraii 60 / 77, C. flava 54 / 66.",
         transform=axC.transAxes, fontsize=6.3, color="#333333", va="top")

fig.suptitle("Figure 3 · Phase 1 sequence audit summary — Conjecture #170 (naturally split jelly-roll socket) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561",
             fontsize=10.2, fontweight="bold", x=0.008, ha="left", y=0.995)
fig.text(0.008, 0.006,
         "Data: NCBI RefSeq GFF/protein FASTA (GCF_003015185.1, GCF_900101825.1, GCF_014202825.1), UniProt REST records (2026-12-27), AlphaFold DB v6 mmCIF models; recomputed by scripts/00_verify_phase1.py → results/phase1_verification.json.\n"
         "Scoped prior-audit statement: no prior independent audit of #170 was found in the public indexes searched on 2026-12-27 (Zenodo snapshot, GitHub, Europe PMC, OpenAlex, Crossref, PostPrint, cached web; X not searched) — 0 teams; not a priority claim.",
         fontsize=6.3, color="#555555", va="bottom")
fig.subplots_adjust(left=0.115, right=0.985, top=0.905, bottom=0.135)

out_png = os.path.join(FIG, "fig3_socket170_cassette_and_audit_summary.png")
out_pdf = os.path.join(FIG, "fig3_socket170_cassette_and_audit_summary.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)
