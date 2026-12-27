# scripts/ — execution notes

**업데이트: 2026-12-27 13:47 KST** · Version 1.0.0

## Phase 1 verification (this paper, §3.1–§3.2)

| Script | Reads | Writes (`results/`) |
| --- | --- | --- |
| `00_verify_phase1.py` | `research/socket-170/raw/` (page JSON, index, NCBI GFF/protein FASTA for 3 genomes, UniProt JSON × 6, AlphaFold DB v6 mmCIF × 6, AFDB API JSON × 6 — not redistributed) and `inputs/af3_*.json` | `phase1_verification.json` — conjecture v3/Open; *A. affigens* operon 538,902–542,286 (3,385 bp; gaps 17+17); 3-genome cassette (gaps 17/17, 19/39, 23/25); recomputed BLOSUM62 local identities + Phase 1 reported values; strict/loose tag counts (51/69, 60/77, 54/66); UniProt status + AFDB v6 length/mean pLDDT (4/6 DELETED); exosortase H; AF3 input checks (chain lengths, sha256, shuffle composition, motif absent in shuffle) |

## AF3 benchmark (this paper, §3.3–§3.6)

| Script | Reads | Writes (`results/`) |
| --- | --- | --- |
| `01_analyze_af3_10models.py` | The two AF3 output folders (`af3_mature_native`, `af3_mature_shuffled`): `summary_confidences_*.json`, `full_data_*.json`, `model_*.cif`, `*_job_request.json`, `templates/`; `inputs/af3_*.json`; optionally `raw/afdb/AF-A0A1G6YD17-F1-model_v6.cif`. Default root: `../../../research/socket-170` (override `--af3-root`). | `af3_10model_table.csv`, `af3_10model_table.json` (10 rows + contact residue lists + 5×5 overlap matrices + Kabsch matrices + template hits + AFDB comparison), `af3_summary.json` (ranges, paired deltas, pocket overlap, convergence, templates, AFDB comparison), `verified_numbers.json` (headline numbers, SHA-256 of the tables, job checks) |
| `02_make_fig1_af3_native_vs_shuffled_10models.py` | `results/af3_10model_table.csv`, `results/af3_summary.json` | `figures/fig1_af3_native_vs_shuffled_10models.png` (300 dpi; 3960×2520 px) + `.pdf` |
| `03_make_fig2_pocket_overlap_and_contacts.py` | `results/af3_10model_table.csv`, `results/af3_10model_table.json`, `results/af3_summary.json` | `figures/fig2_pocket_overlap_and_contacts.png` (300 dpi; 4020×3120 px) + `.pdf` |
| `04_make_fig3_socket170_cassette_and_audit_summary.py` | `results/phase1_verification.json` | `figures/fig3_socket170_cassette_and_audit_summary.png` (300 dpi; 4140×3360 px) + `.pdf` |
| `05_build_ko_pdf.py` | `figures/*.png`, `results/*.json`, Noto Sans/Serif KR fonts under `reports/assets/fonts/` | `MANUSCRIPT_KO.pdf` (Korean PDF; cover, document info, version history, header/footer with `업데이트` stamp) |

Raw AF3 outputs are **not redistributed** (AlphaFold Server Output Terms of Use). `01_analyze_af3_10models.py` verifies name, seed, chain sequences and chain lengths of both executed runs against their `*_job_request.json` and against `inputs/af3_*.json` (2/2 match; `results/verified_numbers.json → job_checks`).

Metric definitions are in the docstring of `01_analyze_af3_10models.py` and in `MANUSCRIPT.md` §2.3:

- ipTM / pTM / ranking_score / has_clash / fraction_disordered: verbatim from `summary_confidences_*.json`.
- Cross-chain PAE minimum: minimum of the 259×13 off-diagonal token block of `full_data.pae` in both directions (`PAE[A,B]` primary; `PAE[B,A]`); `summary_confidences["chain_pair_pae_min"]` carries the same minima to ~0.05 Å and is also stored.
- pLDDT: Cα mean (`B_iso_or_equiv` in the mmCIF): socket chain A (259), tag chain B (13, min/max), all (272).
- Interface: minimum heavy-atom distance; chain-A residues ≤ 4.5 Å from the tag (pocket contact residues); chain-B residues ≤ 4.5 Å from the socket; tag–socket backbone N/O pairs ≤ 3.5 Å (H-bond proxy).
- β-extended interior tag residue (2–12): −160° ≤ φ ≤ −50° and 100° ≤ ψ ≤ 180°.
- Pocket overlap: reference = NAT model 0 contact pocket (31 residues, mature numbering; full-length = +22); 5×5 NAT×SHF count/%/Jaccard matrices; consensus pocket = contacted in ≥ 3/5 models.
- Kabsch Cα RMSD: SVD fit (no reflection); within-run 5×5 over 272 Cα and 259 socket Cα; tag pose deviation = 13 tag Cα RMSD after superposing the 259 socket Cα onto run m0; tag centroid shift; cross-run NAT_i vs SHF_j tag pose deviation.
- AFDB comparison: AF3 chain A (mature 1–259) vs `AF-A0A1G6YD17-F1-model_v6.cif` residues 23–281 (259 Cα).
- Template hits: `templates/*_query_to_hit.json` + PDB entry id from the matching template CIF header (`data_XXXX`): socket 2Y3N/1DAQ/2MTE/2CCL (both runs); tag NAT 6CGR/1RM8, SHF 1D5W/5NKZ/2MXZ.

## Reproduction

```bash
cd publish/socket170-jelly-roll-audit
python3 scripts/00_verify_phase1.py
python3 scripts/01_analyze_af3_10models.py
python3 scripts/02_make_fig1_af3_native_vs_shuffled_10models.py
python3 scripts/03_make_fig2_pocket_overlap_and_contacts.py
python3 scripts/04_make_fig3_socket170_cassette_and_audit_summary.py
python3 scripts/05_build_ko_pdf.py
```

Requirements: Python 3.12, `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `biopython>=1.80`, `reportlab>=4.0`, `pymupdf>=1.24`.
