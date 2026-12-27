# #170 socket jelly-roll — independent computational preprint package: a 10-model AlphaFold Server comparison of a native versus composition-matched shuffled C-terminal tag on the *Aquimonas voraii* socket A0A1G6YD17, a three-genome 3-gene cassette, and a Phase 1 reproducibility audit (public preprint; Zenodo Version DOI 10.5281/zenodo.25676541; Concept DOI 10.5281/zenodo.25676540)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25676541-brightgreen.svg)](https://doi.org/10.5281/zenodo.25676541)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25676540-blue.svg)](https://doi.org/10.5281/zenodo.25676540)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-27 14:00 KST** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25676541](https://doi.org/10.5281/zenodo.25676541)** · **Concept DOI: [10.5281/zenodo.25676540](https://doi.org/10.5281/zenodo.25676540)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** public preprint — GitHub [jacobach5025-blip/socket170-jelly-roll-audit](https://github.com/jacobach5025-blip/socket170-jelly-roll-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/socket170-jelly-roll-audit/releases/tag/v1.0.0) · Zenodo record [25676541](https://zenodo.org/records/25676541) (v1.0.0)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data under AlphaFold Server Output Terms of Use (`terms_of_use.md`)
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. What this package is (and is not)

An independent computational audit of **Claude Conjecture #170** (*A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins*, Version 3, 2026-12-17, <https://conjectures.claude.com/genome-gazing/170>).

It combines:

1. **Phase 1 re-verification** — the *Ahniella affigens* reference operon (`GCF_003015185.1` / `NZ_CP027860.1`, 538,902–542,286 = 3,385 bp), the three-genome 3-gene cassette (socket → DUF4189 partner → large ASH-domain protein in *A. affigens*, *Aquimonas voraii*, *Chiayiivirga flava*), UniProt/AlphaFold DB status of the six cited accessions, C-terminal tag counts (strict 7-mer 51 / loose 69 in *A. affigens* vs 87 reported), and exosortase H annotations.
2. **AF3 10-model test** — **two AlphaFold Server jobs × 5 models = 10 models** on the **mature** socket `A0A1G6YD17` (residues 23–281, 259 aa): **NAT** = native donor tag `VFADGFEGDAAVP` (seed **17002**); **SHF** = composition-matched shuffled tag `GAVDFAPFEDGVA` (seed **17003**). A third prepared input (full-length 1–281 + native tag, seed 17001) was **not** run. All metrics (ipTM, pTM, cross-chain PAE minimum, Cα pLDDT, contacts, H-bond proxy, β-extension, pocket-overlap matrices, Kabsch Cα RMSDs, template hits) were recomputed directly from the raw AF3 outputs in Python.
3. **Scoped prior-audit ledger** — searches of Zenodo (snapshot), GitHub, Europe PMC, OpenAlex, Crossref, PostPrint and cached general web on 2026-12-27.

**Scoped prior-audit statement:** no prior dedicated independent audit of #170 was found in the searched public indexes (**0 teams**); X was not searched **[미확인]**. This is **not a priority claim**.

**It does NOT claim** that the native tag binds the socket, that AF3 confidence establishes pocket specificity (the shuffled tag docks the same patch in 5/5 models, 51.6–71.0 % pocket overlap), that the conjecture's genome-wide GTDB statistics or ESMFold2 co-folding results were reproduced (they are **[미확인]**), or that five models per job are independent replicates (one seed per job). See `NOTICE.md` §5 and `MANUSCRIPT.md` §5.

---

## 2. Headline results (all recomputed by `scripts/00_verify_phase1.py` + `scripts/01_analyze_af3_10models.py`)

### 2.1 Phase 1 — sequence/locus re-verification (Figure 3)

- **Reference operon exact.** *A. affigens* 538,902–542,286 = **3,385 bp**: `WP_146151713.1` (288 aa dockerin-type-I socket) → `WP_106889956.1` (145 aa DUF4189 partner) → `WP_106889957.1` (681 aa ASH-domain large protein), all + strand, 17 + 17 bp gaps.
- **Three-genome 3-gene cassette.** Same order/orientation in *A. voraii* (281/139/434 aa; 19 + 39 bp) and *C. flava* (257/160/420 aa, minus strand; 23 + 25 bp). Recomputed local BLOSUM62 identity (% of alignment columns): socket 34.6–41.8 %, partner 20.6–29.4 %, large protein 23.4–38.3 % (Phase 1 audit reported 38.4–43.6 %, 21.1–32.1 %, 32.0–42.2 % — parameter dependent, all pairs homologous).
- **4/6 cited UniProt accessions are DELETED** (`A0A7C5G353`, `D9PLQ0`, `A0A0Q9L7W7`, `A0A357KMR9`; "Not part of a reference proteome"); the AlphaFold DB v6 mmCIF still serves them (496/267/463/428 aa; mean Cα pLDDT 68.6/69.2/87.4/85.3). `A0A1G6YD17` (281 aa, 82.5) and `A0A7W8FZL3` (160 aa, 83.2) are active.
- **"87 tagged genes" not reproduced.** *A. affigens* proteome (4,590): strict 7-mer `[ILVMF]F.[DN]G[FY]E` **51**, loose `F..G[FY][ED]` **69**. The conjecture's 9-position scoring matrix was not released → reproducibility gap. *A. voraii* 60/77; *C. flava* 54/66. Exosortase H annotated in all three genomes.

### 2.2 AF3 two-run, 10-model comparison (Figures 1–2; Tables 2–3)

| Metric | NAT — native tag `VFADGFEGDAAVP` (17002) | SHF — shuffled tag `GAVDFAPFEDGVA` (17003) | Paired Δ (NAT − SHF) |
| --- | --- | --- | --- |
| **ipTM** | **0.45–0.61** (mean **0.514**; m0 0.61) | **0.39–0.50** (mean **0.462**; m0 0.50) | +0.11/+0.03/+0.03/+0.03/+0.06 (5/5 higher); mean **+0.052** |
| pTM | 0.92–0.93 | 0.92 | +0.002 |
| **Cross-chain PAE min A→B (Å)** | **3.20–6.00** (mean 4.24) | **5.30–5.60** (mean 5.38) | −2.1/−2.1/−0.8/−1.4/+0.7 (4/5 lower); mean **−1.14** |
| **Tag pLDDT (Cα mean)** | **49.33–63.39** (mean **54.19**; m0 63.39) | **44.41–51.96** (mean **48.50**; m0 51.96) | +11.43/+4.62/+2.54/+4.94/+4.92 (5/5 higher); mean **+5.69** |
| Socket pLDDT (259 Cα) | 96.54–96.98 | 96.07–96.50 | mean +0.46 |
| Socket contact residues ≤ 4.5 Å | 22–31 (mean 26.2; m0 **31**) | 21–29 (mean 25.0; m0 23) | mean +1.2 |
| Tag contact residues ≤ 4.5 Å (of 13) | 8–13 | 10–12 | mean 0.0 |
| **Backbone H-bond proxy (N/O ≤ 3.5 Å)** | **5–9** (mean 6.6) | **2–5** (mean 2.8) | +2/+6/+4/+4/+3 (5/5 higher); mean **+3.8** |
| β-extended interior tag residues (of 11) | 4–7 (mean 5.8) | 3–8 (mean 6.6) | mean −0.8 |
| ranking_score | 0.57–0.70 | 0.52–0.61 | mean +0.042 |

- **Pocket overlap (critical self-falsification):** the NAT m0 pocket has **31** residues (full-length 23–30, 42–47, 51–53, 61–64, 72–80, 182, 194–201). The **shuffled** tag contacts the same surface patch in all five models: **16–22 of 31 reference residues shared (51.6–71.0 %; 18/21/22/22/16)**, Jaccard 0.444–0.808 — only modestly below the **within-native** overlap of NAT m1–m4 with m0 (**19–22; 61.3–71.0 %**). NAT consensus (≥ 3/5) 28 residues; SHF consensus 25 residues (24 shared with NAT consensus). **AF3 alone does not establish pocket-position specificity of the native tag.**
- **Convergence:** socket Cα RMSD within a run 0.28–0.55 Å, but tag pose Cα RMSD (after socket fit) to run m0 is **0–23.8 Å (NAT)** and **0–18.2 Å (SHF)**; cross-run NAT vs SHF tag pose 7.0–22.0 Å. No run converges on a single tag pose.
- **Template hits:** both tag chains were template-guided (NAT: 6CGR, 1RM8; SHF: 1D5W, 5NKZ, 2MXZ); socket templates identical (2Y3N, 1DAQ, 2MTE, 2CCL) — not a symmetric de novo test.
- **AF3 chain A vs AlphaFold DB v6 monomer model:** Cα RMSD 1.83–1.94 Å over 259 Cα (max local deviation 13.6–14.0 Å at termini).
- **Not proven:** in vitro binding is **untested**; all ipTM < 0.8 and tag pLDDT < 70 (low-confidence regime); five models per job share one seed; the shuffled tag still docks the same patch.

**Figure 1** — `figures/fig1_af3_native_vs_shuffled_10models.png` (3960 × 2520 px, 300 dpi): (A) ipTM, (B) tag pLDDT, (C) cross-chain PAE min, (D) backbone H-bond proxy, (E) socket contact residues, (F) tag pose deviation from run m0.
**Figure 2** — `figures/fig2_pocket_overlap_and_contacts.png` (4020 × 3120 px, 300 dpi): (A) 5×5 NAT×SHF pocket-overlap heat map, (B) SHF vs NAT m0 pocket 16–22/31 (51.6–71.0 %) with within-NAT band, (C) per-residue contact frequency along the socket.
**Figure 3** — `figures/fig3_socket170_cassette_and_audit_summary.png` (4140 × 3360 px, 300 dpi): (A) three-genome 3-gene cassette, (B) 4/6 UniProt DELETED → AFDB v6 recovery, (C) 87 vs 51/69 non-reproduction.

---

## 3. Package map

| Path | Content |
| --- | --- |
| `MANUSCRIPT.md` | Full English manuscript (abstract, methods, results, discussion, limitations, references, Appendix A per-model table, Appendix B verdict, Appendix C glossary) |
| `MANUSCRIPT_KO.pdf` | Korean manuscript PDF (ReportLab, Noto Sans/Serif KR; cover, document information table, version history, header/footer with `업데이트` stamp, all three figures and tables) |
| `README.md` | This file |
| `CITATION.cff` | Citation metadata (author: Gilboda (@gilboda1), Ph.D.; ORCID 0009-0007-7658-6561; v1.0.0 Version DOI 10.5281/zenodo.25676541; Concept DOI 10.5281/zenodo.25676540) |
| `NOTICE.md` | Attribution, AI-collaboration notice, prior-work respect, AF3 terms, what the package does NOT claim |
| `LICENSE`, `LICENSE-DATA` | MIT (code) · CC BY 4.0 (text, tables, figures) |
| `terms_of_use.md` | AlphaFold Server Output Terms of Use (verbatim copy) |
| `inputs/` | 3 AF3 job-request JSONs, `socket170_sequences_verified.fasta`, `socket170_metadata.json`, `README_inputs.md`, `PHASE1_AUDIT_2026-12-27.md`, `README_inputs_phase1_original.md` |
| `scripts/00_verify_phase1.py` | Re-verifies the Phase 1 sequence audit from `research/socket-170/raw` → `results/phase1_verification.json` |
| `scripts/01_analyze_af3_10models.py` | Recomputes all 10-model metrics, contact lists, 5×5 overlap/Kabsch matrices, template hits, AFDB comparison → `results/` |
| `scripts/02_make_fig1_af3_native_vs_shuffled_10models.py` | Figure 1 |
| `scripts/03_make_fig2_pocket_overlap_and_contacts.py` | Figure 2 |
| `scripts/04_make_fig3_socket170_cassette_and_audit_summary.py` | Figure 3 |
| `scripts/05_build_ko_pdf.py` | Builds `MANUSCRIPT_KO.pdf` (needs Noto KR fonts in `reports/assets/fonts/`) |
| `scripts/README.md` | Script execution notes |
| `results/af3_10model_table.csv` / `.json` | 10-model table + contact residue lists + 5×5 overlap matrices + Kabsch matrices + template hits + AFDB comparison |
| `results/af3_summary.json` | Per-run ranges, paired deltas, pocket overlap, convergence, templates, AFDB comparison |
| `results/verified_numbers.json` | Headline numbers, SHA-256 of the two tables, job-request checks |
| `results/phase1_verification.json` | Phase 1 re-verification output (operon, synteny, identities, tag counts, UniProt/AFDB status, exosortase H, AF3 input checks) |
| `figures/` | 3 figures, PNG (300 dpi) + PDF |
| `requirements.txt`, `.gitignore` | Python requirements; raw AF3 outputs and research data excluded |

---

## 4. Reproduce

```bash
cd publish/socket170-jelly-roll-audit
python3 scripts/00_verify_phase1.py
python3 scripts/01_analyze_af3_10models.py
python3 scripts/02_make_fig1_af3_native_vs_shuffled_10models.py
python3 scripts/03_make_fig2_pocket_overlap_and_contacts.py
python3 scripts/04_make_fig3_socket170_cassette_and_audit_summary.py
python3 scripts/05_build_ko_pdf.py
```

`00_verify_phase1.py` needs the public raw records in `research/socket-170/raw/` (not redistributed); `01_analyze_af3_10models.py` needs the raw AF3 output folders `research/socket-170/af3_mature_native/` and `af3_mature_shuffled/` (not redistributed, AF3 Output Terms). Use `--research-root` / `--af3-root` to point elsewhere.

Requirements: Python 3.12, `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `biopython>=1.80`, `reportlab>=4.0`, `pymupdf>=1.24`.

---

## 5. Licence and terms

- Code (`scripts/`): MIT — `LICENSE`.
- Manuscript, derived results, figures and AF3 input JSONs: CC BY 4.0 — `LICENSE-DATA`, except that AlphaFold Server output (and derivatives thereof) remains subject to the AlphaFold Server Output Terms of Use (`terms_of_use.md`).
- Public database records (NCBI RefSeq, UniProt, AlphaFold DB, PDB) remain subject to their providers' terms. No individual-level human data are involved.

**Suggested citation:** Gilboda (@gilboda1), Ph.D. *An independent computational audit of Claude Conjecture #170: a 10-model AlphaFold Server comparison of a native versus composition-matched shuffled C-terminal tag on the Aquimonas voraii jelly-roll "socket" A0A1G6YD17, a three-genome cassette synteny, and a Phase 1 reproducibility audit.* Version 1.0.0, 2026-12-27 (업데이트: 2026-12-27 14:00 KST). Zenodo v1.0.0 Version DOI [10.5281/zenodo.25676541](https://doi.org/10.5281/zenodo.25676541) (Concept DOI [10.5281/zenodo.25676540](https://doi.org/10.5281/zenodo.25676540)); GitHub Release v1.0.0 (<https://github.com/jacobach5025-blip/socket170-jelly-roll-audit/releases/tag/v1.0.0>); ORCID 0009-0007-7658-6561.
