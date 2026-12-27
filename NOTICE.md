# NOTICE — attribution, AF3 terms, prior-work respect and licence scope

**Version 1.0.0 · 업데이트: 2026-12-27 14:00 KST**

> **Status note (업데이트: 2026-12-27 14:00 KST).** This is the **public preprint package** for Claude Conjecture #170 — GitHub [jacobach5025-blip/socket170-jelly-roll-audit](https://github.com/jacobach5025-blip/socket170-jelly-roll-audit) (Release `v1.0.0`), archived on Zenodo at record [25676541](https://zenodo.org/records/25676541): **Version DOI [10.5281/zenodo.25676541](https://doi.org/10.5281/zenodo.25676541)** (Concept DOI [10.5281/zenodo.25676540](https://doi.org/10.5281/zenodo.25676540)). **Two** AlphaFold Server inputs were executed by the author: (i) `af3_170_A0A1G6YD17_mature_native.json` — mature *Aquimonas voraii* socket A0A1G6YD17 (residues 23–281, 259 aa) × native donor tag `VFADGFEGDAAVP` (13 aa), seed **17002**, 5 models; (ii) `af3_170_A0A1G6YD17_mature_shuffled.json` — same mature socket × composition-matched shuffled tag `GAVDFAPFEDGVA` (13 aa), seed **17003**, 5 models — **10 models in total**. A third prepared input, `af3_170_A0A1G6YD17_full_native.json` (full-length 1–281 socket + native tag, seed 17001), was **not executed**.

## 1. Scope

This package is the record of a computational preprint prepared on 2026-12-27 (KST) that independently audits Claude Conjecture #170 (naturally split jelly-roll "socket"; IFxDGFE-like C-terminal tags). It contains no new wet-lab data and has not been peer reviewed. **Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561). **Status:** public preprint — GitHub Release `v1.0.0`; Zenodo record [25676541](https://zenodo.org/records/25676541) (v1.0.0 Version DOI [10.5281/zenodo.25676541](https://doi.org/10.5281/zenodo.25676541); Concept DOI [10.5281/zenodo.25676540](https://doi.org/10.5281/zenodo.25676540)).

## 2. AI collaboration notice

The analysis scripts, figures, manuscript text and this notice were prepared by Gilboda (@gilboda1), Ph.D., working with an AI research assistant (Claude-based agent, Anthropic) in the Gilboda one-person laboratory as a computational and editorial aid. All quantitative statements are traceable to the scripts in `scripts/` and the JSON/CSV files in `results/` and can be recomputed from public data and the local raw AF3 outputs. The author is responsible for all scientific claims, interpretations and errors. AI tools were not authors and are not listed as such.

## 3. Prior independent work — respect and citation

Conjecture #170 was searched in public indexes on 2026-12-27 (Zenodo snapshot of 36 "Claude Conjectures" + 29 "Claude Conjecture" records, GitHub, Europe PMC, OpenAlex, Crossref, PostPrint, cached general web); **no prior dedicated independent audit was found (0 teams)** within those indexes (X not searched). This is a scoped index statement, not a priority claim. We explicitly acknowledge:

- **Anthropic** — *Claude Conjectures — Conjecture #170: A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins*, Version 3, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/170> (status conjecture/Open; content_sha256 3caf5ce0cc9c141b6f18b68bfadd18cd23b62f4d3d8cc7fa4b92b8a0552595e9).
- **Meta-audits of the full 270-conjecture set** (Saluca, Yanfeng Liu, papipablito7, qedcheck and others; e.g. PostPrint mirrors, `qedcheck/ai-scientist-audit-2026`, `LBD-Literature-Based-Discovery/conjecture-lab`) scan all conjectures at metadata level; none contains a #170-specific data audit. They are acknowledged and not counted as dedicated audits.
- **UniProt Consortium** — UniProtKB records `A0A1G6YD17`, `A0A1G6VLS4`, `A0A7W8FZL3`, `A0A7C5G353`, `D9PLQ0`, `A0A0Q9L7W7`, `A0A357KMR9` (accessed 2026-12-27).
- **AlphaFold DB (DeepMind / EMBL-EBI)** — v6 models for the six citation accessions (accessed 2026-12-27).
- **NCBI RefSeq** — genomes `GCF_003015185.1` (*Ahniella affigens*, `NZ_CP027860.1`), `GCF_900101825.1` (*Aquimonas voraii*, `NZ_FNAG01000009.1`), `GCF_014202825.1` (*Chiayiivirga flava*, `NZ_JACHHP010000001.1`).
- **RCSB PDB** — 8Q2A (TtX122B, *Teredinibacter turnerae* TERTU_2913), 2Y3N (type II cohesin–dockerin, *Bacteroides cellulosolvens*), 3ZYP (Cip1), 6SXT (GH54 α-L-arabinofuranosidase).
- **AlphaFold 3 / AlphaFold Server** — Abramson et al., *Nature* **630**, 493–500 (2024); Jumper et al., *Nature* **596**, 583–589 (2021).

Prior-work files were read for comparison only; their content remains under their authors' terms, and nothing from them is relicensed here.

## 4. AlphaFold terms and AF3 status

- **AlphaFold Server output (two completed jobs: `socket170_A0A1G6YD17_mature_native`, seed 17002, 5 models; `socket170_A0A1G6YD17_mature_shuffled`, seed 17003, 5 models — 10 models total).** The summary confidence metrics (ipTM/pTM, chain pTM, chain iptm, chain-pair PAE minimum, fraction_disordered, has_clash), PAE-derived statistics, pLDDT values, contacts, distances and RMSDs reported in `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/af3_10model_table.csv`, `results/af3_10model_table.json`, `results/af3_summary.json`, `results/verified_numbers.json`, and `figures/fig1_af3_native_vs_shuffled_10models.png`, `figures/fig2_pocket_overlap_and_contacts.png` are derived from AlphaFold Server output and remain subject to the **AlphaFold Server Output Terms of Use** (`terms_of_use.md`; <https://alphafoldserver.com/output-terms>). Our use is non-commercial academic research with open publication; no commercial use, no automated ligand-docking, no model training. **No AF3 output coordinates (CIF), full_data JSON, PAE matrices or MSAs are redistributed.** AF3 reports neither ΔΔG nor binding affinity. AF3 does not prove binding: **in vitro binding was not tested**; the composition-matched shuffled tag still docks the same socket surface patch in 5/5 models (16–22 of 31 reference-pocket residues, 51.6–71.0 %), and tag poses do not converge. Both tag chains had structure templates (NAT: 6CGR, 1RM8; SHF: 1D5W, 5NKZ, 2MXZ; socket in both: 2Y3N, 1DAQ, 2MTE, 2CCL), so the comparison is not a symmetric de novo docking test. Five models per job share one seed and are not independent biological replicates.
- **AlphaFold Server inputs.** The two submitted job-request JSONs match the `inputs/` JSONs (names, seeds 17002/17003, chain sequences and lengths 259+13, 259+13; verified by `scripts/01_analyze_af3_10models.py`, `results/verified_numbers.json → job_checks`). Submitting AF3 jobs requires compliance with the AlphaFold Server Output Terms of Use.
- **Public databases.** NCBI RefSeq, UniProt REST and AlphaFold DB v6 were queried/saved on 2026-12-27; records remain subject to their providers' terms. No individual-level human data are involved.

## 5. What this package does NOT claim

1. No priority claim ("first audit" beyond the scoped 0-team statement for the searched indexes; X not searched).
2. No claim that the native tag **binds** the socket, or any affinity/functional claim — in vitro binding is untested, and AF3 is a structural-compatibility prediction.
3. No claim of pocket-position specificity for the native tag: the composition-matched shuffled tag also docks the same socket surface patch in 5/5 models (16–22 of 31, 51.6–71.0 %), and tag poses do not converge.
4. No claim that the conjecture's genome-wide statistics (199,214 GTDB genomes, 546 sockets, 478 with ≥ 3 tags, 250/198,668, 21,187/421 motifs, 12,769/61, 6,887/34, 17/20, 33/34, 14/17, 0/48, TM 0.71/0.38/0.65) or ESMFold2 co-folding were reproduced — they are **[미확인]**; the 9-position scoring matrix is not public, so "87 tagged genes" cannot be reproduced (strict 51 / loose 69).
5. No claim that the three-genome cassette proves binding or that the large protein is a surface anchor.
6. No claim that the five models of a job are independent replicates (one seed per job).
7. No wet-lab or clinical claim; not medical advice.

## 6. Licences

- **Code** (`scripts/`): MIT Licence — `LICENSE`.
- **Manuscript, derived results, figures and AF3 input JSONs** (`MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/`, `figures/`, `inputs/`): Creative Commons Attribution 4.0 International — `LICENSE-DATA`, except that AlphaFold Server output (and derivatives thereof) remains subject to the AlphaFold Server Output Terms of Use (§4).
- **Source data** remain subject to their providers' terms. No individual-level human data are redistributed.
