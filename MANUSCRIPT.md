# An independent computational audit of Claude Conjecture #170: a 10-model AlphaFold Server comparison of a native versus composition-matched shuffled C-terminal tag on the *Aquimonas voraii* jelly-roll "socket" A0A1G6YD17, a three-genome cassette synteny, and a Phase 1 reproducibility audit

**Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** 0009-0007-7658-6561
**Version:** 1.0.0 · **Resource type:** Preprint (computational; not peer reviewed; no wet-lab data)
**DOI:** [10.5281/zenodo.25676541](https://doi.org/10.5281/zenodo.25676541) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25676540](https://doi.org/10.5281/zenodo.25676540); Zenodo record <https://zenodo.org/records/25676541>)
**Status:** public preprint — GitHub [jacobach5025-blip/socket170-jelly-roll-audit](https://github.com/jacobach5025-blip/socket170-jelly-roll-audit), Release `v1.0.0`; archived on Zenodo · **Data date:** 2026-12-27 (KST)
**업데이트: 2026-12-27 14:00 KST**
**Licence:** code MIT (`LICENSE`); manuscript, tables, figures CC BY 4.0 (`LICENSE-DATA`); AF3-derived data under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)

> **AlphaFold Server Output Terms of Use.** Confidence metrics, PAE-derived statistics, pLDDT values, contacts and RMSDs reported here are derived from AlphaFold Server outputs and remain subject to the AlphaFold Server Output Terms of Use at <https://alphafoldserver.com/output-terms>. No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed in this package.

> **Honest-scope notice (업데이트: 2026-12-27 14:00 KST).** In the public indexes searched on 2026-12-27 (Zenodo snapshot, GitHub, Europe PMC, OpenAlex, Crossref, PostPrint and cached general web) **no prior dedicated independent audit of Conjecture #170 was found (0 teams)**; this is a statement about those indexes only (X was not searched) and is **not a priority claim**. No wet-lab experiment was performed: **in vitro binding is untested**. AF3 output is a structural-compatibility prediction, not proof of binding or function. The five models of a job share one seed and are **not independent biological replicates**. The shuffled control tag still docks onto the same socket surface patch in **all five** models (**16–22 of 31** reference-pocket residues shared, **51.6–71.0 %**), so **AF3 alone does not establish pocket-position specificity of the native tag**.

---

## Abstract

**Background.** Claude Conjecture #170 (Version 3, released 17 December 2026, status conjecture/Open; <https://conjectures.claude.com/genome-gazing/170>) proposes that bacteria across the GTDB encode a "socket" protein that has lost the first β-strand of a jelly-roll domain, and dozens of exported proteins ending in an `IFxDGFE`-like C-terminal tag whose role could be to complement that missing strand. Its AlphaFold DB evidence cites six accessions and reports, among other values, **87 tagged genes** in *Ahniella affigens*, with a β-strand-complementation model (TtX122B, PDB 8Q2A) and ESMFold2 co-folding of socket + tag (33/34 long-tag and 14/17 short-tag correct register, versus 0/48 reversed/shuffled controls).

**Methods.** *Phase 1 (sequence/locus audit, re-verified here):* the reference *A. affigens* operon coordinates and gene order; a three-genome cassette comparison (*A. affigens*, *Aquimonas voraii*, *Chiayiivirga flava*); UniProt/AlphaFold DB status of the six cited accessions; C-terminal tag counts with a strict 7-mer `[ILVMF]F.[DN]G[FY]E` and a loose `F..G[FY][ED]` pattern; exosortase H annotations. *Phase 2 (AlphaFold Server, AF3):* two jobs × 5 models = **10 models** of the **mature** socket `A0A1G6YD17` (residues 23–281, 259 aa): **(i) NAT** — mature socket + the native donor tag `VFADGFEGDAAVP` (13 aa; C-terminal 13 residues of the same-genome donor `A0A1G6VLS4`, seed **17002**), and **(ii) SHF** — the same socket + a composition-matched shuffled tag `GAVDFAPFEDGVA` (same composition V2 F2 A3 D2 G2 E1 P1, no strict/loose motif, not reversed, seed **17003**). A third prepared input (full-length socket 1–281 + native tag, seed 17001) was **not** executed. Every metric — ipTM, pTM, cross-chain PAE minimum (259×13 token block), Cα pLDDT, interface contacts (≤ 4.5 Å heavy atom), backbone H-bond proxy (N/O ≤ 3.5 Å), β-extension dihedrals, pocket overlap matrices, Kabsch Cα RMSDs and template-hit records — was recomputed directly from raw AF3 output in Python (`scripts/01_analyze_af3_10models.py`).

**Results.** *(1) Phase 1 re-verification.* The reference operon is exact: `GCF_003015185.1` / `NZ_CP027860.1` **538,902–542,286** (3,385 bp) encodes dockerin-type-I socket `WP_146151713.1` (288 aa) → DUF4189 partner `WP_106889956.1` (145 aa) → large ASH-domain protein `WP_106889957.1` (681 aa), all + strand with 17 + 17 bp gaps. The same **three-gene cassette** (socket → partner → large protein) is present in *Aquimonas voraii* (281/139/434 aa; gaps 19 + 39 bp) and *Chiayiivirga flava* (257/160/420 aa, minus strand; gaps 23 + 25 bp). Of the six AlphaFold DB accessions cited by the conjecture, **4/6 are Inactive/DELETED in UniProt** (`A0A7C5G353`, `D9PLQ0`, `A0A0Q9L7W7`, `A0A357KMR9`; "Not part of a reference proteome"), but their AlphaFold DB v6 mmCIF models still served sequence and fold (lengths 496/267/463/428 aa; mean Cα pLDDT 68.6/69.2/87.4/85.3). For *A. affigens*, the conjecture's **87 tagged genes is not reproduced**: a strict 7-mer gives **51**, a loose pattern **69** (the 9-position scoring matrix was not released; this is a reproducibility gap, not proven error). *Aquimonas* and *Chiayiivirga* give 60/77 and 54/66 (strict/loose). All three genomes encode an annotated exosortase H. *(2) AF3 10-model comparison.* The native tag receives a **modest but consistent edge**: ipTM **0.45–0.61 (mean 0.514)** vs **0.39–0.50 (mean 0.462)**, higher in 5/5 model pairs (paired Δ +0.11, +0.03, +0.03, +0.03, +0.06; mean +0.052; m0 0.61 vs 0.50); tag Cα pLDDT **49.33–63.39 (mean 54.19)** vs **44.41–51.96 (mean 48.50)**, higher in 5/5 (mean +5.69); cross-chain PAE minimum (A→B) **3.20–6.00 Å (mean 4.24)** vs **5.30–5.60 Å (mean 5.38)**, lower in 4/5 (NAT m4 = 6.00 Å is the exception); tag–socket backbone H-bond proxy **5–9** vs **2–5**, higher in 5/5. Socket pLDDT is uniformly high (96.07–96.98) and pTM is 0.92–0.93 in both runs — the socket fold is confident and unchanged; the tag is the uncertain part, and **no model reaches high confidence** (all ipTM < 0.8; tag pLDDT < 70). *(3) Pocket overlap — the critical self-falsification.* In NAT model 0, **31** socket residues contact the tag (≤ 4.5 Å; full-length numbering 23–30, 42–47, 51–53, 61–64, 72–80, 182, 194–201). The shuffled tag contacts the **same surface patch** in all five models: **16–22 of 31 reference residues shared (51.6–71.0 %; 18/21/22/22/16)**, Jaccard 0.444–0.808 — only modestly below the **within-native** overlap of NAT m1–m4 with NAT m0 (**19–22 of 31; 61.3–71.0 %**). The NAT consensus pocket (≥ 3/5 models) has 28 residues and the SHF consensus 25 residues, of which **24** fall in the NAT consensus. The per-residue contact profile is the same in both runs (N-term, central loop cluster, C-flank). Therefore **AF3 provides no pocket-position specificity for the native motif**: the shuffled tag also enters the same pocket with ipTM 0.50 and 51.6–71.0 % pocket overlap. *(4) Convergence.* Socket Cα RMSD within a run is 0.28–0.55 Å, but tag poses do not converge: after superposing the 259 socket Cα, tag Cα pose RMSD to the run's m0 is **0–23.8 Å (NAT)** and **0–18.2 Å (SHF)**; the SHF models m0–m3 are comparatively clustered (tag centroid shift 0.6–1.9 Å) while NAT models sample more poses (centroid shift 6.0–15.1 Å). Tag Cα pose deviation between NAT and SHF models is 7.0–22.0 Å (mean 12.9 Å). *(5) Template hits.* Both tag chains had AF3 structural templates (NAT: 6CGR, 1RM8; SHF: 1D5W, 5NKZ, 2MXZ); the socket used the same templates in both runs (2Y3N — the type II cohesin–dockerin structure cited in Phase 1 —, 1DAQ, 2MTE, 2CCL). The comparison is therefore not a symmetric de novo peptide-folding test. *(6) Prior-audit ledger.* 0 dedicated prior audits in the searched public indexes (Zenodo snapshot, GitHub, Europe PMC, OpenAlex, Crossref, PostPrint, cached web); X not searched [미확인].

**Conclusion.** The Phase 1 sequence audit is reproducible against public data (exact operon; conserved three-gene cassette; 4/6 deleted UniProt links recoverable from AlphaFold DB; 87 tagged genes is a non-reproducible, matrix-undisclosed number). The AF3 10-model test shows that **AF3 gives the native tag a small, consistent confidence advantage over a composition-matched shuffle, but the shuffle still docks onto the same socket surface patch with comparable contact overlap and no run converges on a single tag pose**. This is **not** evidence of binding, affinity or in vivo function: binding is untested, five models per job share one seed, the shuffled tag is not a non-binder in AF3, and the native-vs-shuffle gap (mean ipTM +0.052; tag pLDDT +5.7; PAE −1.1 Å) lies within the low-confidence regime. The decisive next step is a wet-lab binding assay (purified socket + synthetic native and shuffled tag peptides; ITC/SPR or pull-down) and a symmetric, template-free AF3/ESMFold test across multiple tags, followed by mutagenesis of the pocket.

**Keywords:** Claude Conjecture #170, jelly-roll socket, strand complementation, IFxDGFE tag, `VFADGFEGDAAVP`, *Aquimonas voraii*, `A0A1G6YD17`, *Ahniella affigens*, *Chiayiivirga flava*, DUF4189, dockerin, AlphaFold Server, AlphaFold 3, composition-matched shuffle, pocket overlap, ipTM, PAE, pLDDT

---

### Document information

| Item | Value |
| --- | --- |
| Title | An independent computational audit of Claude Conjecture #170: a 10-model AlphaFold Server comparison of a native versus composition-matched shuffled C-terminal tag on the *Aquimonas voraii* jelly-roll "socket" A0A1G6YD17, a three-genome cassette synteny, and a Phase 1 reproducibility audit |
| Author | Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 |
| Version · resource type | v1.0.0 · **Preprint** (computational; not peer reviewed; no wet-lab data) |
| DOI | [10.5281/zenodo.25676541](https://doi.org/10.5281/zenodo.25676541) (v1.0.0 Version DOI) · [10.5281/zenodo.25676540](https://doi.org/10.5281/zenodo.25676540) (Concept DOI) |
| Status | public preprint — GitHub Release `v1.0.0` · Zenodo record 25676541 |
| **업데이트** | **업데이트: 2026-12-27 14:00 KST** |
| Data date | 2026-12-27 (KST): AF3 outputs of 2 jobs (10 models), NCBI RefSeq GFF/proteomes, UniProt REST, AlphaFold DB v6, conjecture page JSON |
| AF3 inputs | 3 job-request JSONs (`inputs/`); executed: `mature_native` (seed 17002) and `mature_shuffled` (seed 17003); prepared but not executed: `full_native` (seed 17001) |
| Licence | code MIT; text, tables, figures CC BY 4.0; AF3-derived data under AlphaFold Server Output Terms of Use |
| Status | computational preprint; no wet-lab data; medical advice not given |

**Version history**

| Version | Date · update | Changes |
| --- | --- | --- |
| **v1.0.0** | 2026-12-27 · **업데이트: 2026-12-27 14:00 KST** | First build of the #170 package (public GitHub repository + Release `v1.0.0`; Zenodo v1.0.0 Version DOI 10.5281/zenodo.25676541, Concept DOI 10.5281/zenodo.25676540): Phase 1 re-verification (`scripts/00_verify_phase1.py` → `results/phase1_verification.json`); AF3 2-run, 10-model recomputation (`scripts/01_analyze_af3_10models.py` → `results/af3_10model_table.csv/.json`, `af3_summary.json`, `verified_numbers.json`); Figures 1–3 (300 dpi PNG + PDF); `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `README.md`, `CITATION.cff`, `NOTICE.md`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md`; local git single commit. Metadata-only follow-up (업데이트: 2026-12-27 14:00 KST): Zenodo DOI and Release link recorded in `README.md`, `CITATION.cff`, `NOTICE.md`, `MANUSCRIPT.md`, `LICENSE`, `LICENSE-DATA`; scientific text, numbers, scripts, figures and PDF unchanged. |

---

## 1. Introduction

### 1.1 The conjecture

Claude Conjecture #170 (Anthropic, Version 3, released 17 December 2026; `content_sha256 3caf5ce0…2595e9`; status conjecture/Open; <https://conjectures.claude.com/genome-gazing/170>) is titled *"A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins"* [1]. Its card states: *"Hundreds of bacterial genomes encode a protein predicted to lack a β-strand, along with dozens of proteins that end in a motif resembling that strand."* The conjecture makes six claims:

| # | Conjecture claim | Evidence offered in [1] |
| --- | --- | --- |
| C1 | Bacterial genomes across the GTDB encode a "socket" protein that has lost the first β-strand of a jelly-roll domain; 546 sockets in 199,214 genomes, 478 (87.5 %) with ≥ 3 C-terminal `IFxDGFE`-like tags vs 250 (0.13 %) of 198,668 socket-less genomes (~696-fold). | GTDB genomes; 9-position scoring matrix |
| C2 | Tags concentrate at the C-terminus of exported proteins: 21,187 motifs within 19 residues of the stop codon in 508 socket genomes (vs 421 in a matched upstream window); median 36 tagged proteins per genome; 76 % carry a predicted export signal; tag-rich (≥ 8) 40/40 genomes have a socket, tag-poor (≤ 1) 5/710; phylogenetic contrast 17/20. | 9 clade genomes, signal peptides |
| C3 | Socket and tag are complementary: whole domain 450 of 445 cases have a Trp 4–11 residues after the motif; socket with Trp prefers short tags (12,769 vs 61), socket without Trp prefers long tags (6,887 vs 34); coevolution coupling in 765 domains (z = 3.5). | motif and Trp counting |
| C4 | Structurally the socket is a jelly-roll lacking the first β-strand of TtX122B (PDB 8Q2A; residues 39–50), and the tag fills that site. ESMFold2 co-folding gives the correct register in 33/34 long-tag and 14/17 short-tag cases; reversed/shuffled controls 0/48; example TM-score 0.71 (207 residues) / 0.38 (428 residues) for A0A357KMR9; whole domain A0A7C5G353 vs 8Q2A TM 0.65. | 6 AlphaFold DB accessions, Foldseek, ESMFold2 |
| C5 | Anchor / sorting-signal possibility: among 536 sockets, 325 unanchored, 42 SLH, 169 dockerin; 135/169 dockerin sockets have a cohesin neighbour; tag-rich Xanthomonadales all have exosortase H. | genome context, domain annotations |
| C6 | Follow-ups: homologues of tagged proteins with a whole jelly-roll 771/3,744 vs untagged 79/7,200; a dockerin socket–cohesin adaptor may tether many proteins to the cell. | homology counts |

The conjecture itself acknowledges: (a) socket–tag co-occurrence may reflect shared descent rather than binding; (b) some phylogenetic contrasts fell short of the 70 % expectation; (c) in ESMFold2 long tags attach to tags from other genera (33/33) and single-residue variants mostly still attach; (d) **binding was never tested experimentally**; (e) the tag may be a C-terminal sorting signal.

### 1.2 Scope of this audit and the prior-audit ledger

This package asks a narrow set of questions answerable **computationally from public data and AlphaFold Server**: (i) is the Phase 1 sequence/locus audit reproducible (operon coordinates, three-genome cassette, UniProt/AFDB status, 87 tagged genes, exosortase H)? (ii) does AF3 place the native 13-residue donor tag `VFADGFEGDAAVP` on the mature socket differently from a **composition-matched shuffled** 13-residue tag? (iii) how do confidence (ipTM, pTM, PAE), tag pLDDT, interface contacts and pocket overlap compare? It does **not** test binding, affinity or function, and it does not re-run the conjecture's genome-wide GTDB statistics or ESMFold2 co-folding.

**Table 1. Prior-audit ledger (searched 2026-12-27; scoped to the public indexes listed).**

| Source | Search performed | Finding related to #170 | Verdict |
| --- | --- | --- | --- |
| **Claude Conjectures site** | page JSON and index (revision 1797962665) | `#170` Version 3, status conjecture, `status_changed_at: null`, no `is_work_active` → **Open** | conjecture page only |
| **Zenodo** | 11:39 KST scouting snapshot of 36 "Claude Conjectures" + 29 "Claude Conjecture" records (mapped by conjecture number) | no dedicated #170 record; a direct re-query around 12:00 KST returned Cloudflare 403 ("unusual traffic") | **0 dedicated** (snapshot) [선행검증] |
| **GitHub** | `Claude Conjecture 170`, `socket jelly roll`, `IFxDGFE`, `jelly-roll socket`, `conjecture-170` | 0 relevant repositories (`conjecture-170` hits are unrelated Lean/maths repos); meta repositories `qedcheck/ai-scientist-audit-2026` and `LBD-Literature-Based-Discovery/conjecture-lab` contain no #170-specific audit | **0** |
| **Europe PMC** | `"Claude Conjecture" AND 170`, `"Claude Conjectures" AND socket`, `"IFxDGFE"`, `"naturally split jelly-roll"`, `socket AND jelly-roll AND bacteria` | 0 relevant papers (7 structural-biology hits unrelated) | **0** |
| **OpenAlex / Crossref** | `naturally split jelly-roll`, `IFxDGFE`, `socket jelly-roll bacteria` | 0 related papers | **0** |
| **PostPrint** | `site:postprint.net` search | only meta claim–evidence audits of the full 270-conjecture set (e.g. Yanfeng Liu); no #170 data audit | **0 dedicated** |
| **General web (cached)** | conjecture title, `socket jelly-roll bacterial exported tag` | Anthropic pages, grant notices, news; no #170 dedicated audit/preprint | **0** |
| **X (Twitter)** | not searched | — | **[미확인]** |

**Scoped statement:** no prior dedicated independent audit of #170 was found in these public indexes (**0 teams**); meta-audits that scan all 270 conjectures at metadata level (Saluca, Liu, papipablito7, qedcheck and others) are not counted as dedicated audits but are acknowledged. This is **not a priority claim**; X replies, private Slack and unpublished preprints are outside the indexes searched.

---

## 2. Methods

### 2.1 Phase 1 re-verification

`scripts/00_verify_phase1.py` reads the saved public records under `research/socket-170/raw/` (not redistributed) and recomputes: (i) the conjecture page metadata; (ii) the reference *A. affigens* operon coordinates and intergenic gaps from the NCBI GFF (`GCF_003015185.1_genomic.gff`); (iii) the three-genome cassette from the GFF and protein FASTA of *A. affigens* (`GCF_003015185.1`), *Aquimonas voraii* (`GCF_900101825.1`) and *Chiayiivirga flava* (`GCF_014202825.1`); (iv) pairwise local BLOSUM62 identities (Biopython `PairwiseAligner`, local mode, open −10, extend −0.5; identity = identities / alignment columns); (v) C-terminal tag counts within 19 residues of the stop codon using strict 7-mer `[ILVMF]F.[DN]G[FY]E` and loose `F..G[FY][ED]` regexes; (vi) UniProt REST status and AlphaFold DB v6 mmCIF length/mean Cα pLDDT (B-factor) for the six cited accessions; (vii) exosortase H keyword annotations. The Phase 1 audit's previously reported identity percentages are stored alongside the recomputation for comparison.

### 2.2 AlphaFold Server job design

Inputs were prepared from public sequence records and verified (sha256, chain lengths, composition identity, motif absence in the shuffle). Per the Phase 1 design, the **mature** socket (signal peptide 1–22 excised; 23–281, 259 aa) was the primary test construct.

| Job | File (`inputs/`) | Chain A (socket) | Chain B (13-residue tag) | Total aa | Seed | Status |
| --- | --- | --- | --- | ---: | --- | --- |
| **NAT** | `af3_170_A0A1G6YD17_mature_native.json` | mature 23–281 (259 aa) | `VFADGFEGDAAVP` (native; C-terminal 13 aa of same-genome donor `A0A1G6VLS4`) | 272 | 17002 | **executed, 5 models** |
| **SHF** | `af3_170_A0A1G6YD17_mature_shuffled.json` | mature 23–281 (259 aa) | `GAVDFAPFEDGVA` (composition-matched shuffle; same composition V2 F2 A3 D2 G2 E1 P1; no strict/loose motif; not the reverse) | 272 | 17003 | **executed, 5 models** |
| full | `af3_170_A0A1G6YD17_full_native.json` | full 1–281 (281 aa) | `VFADGFEGDAAVP` | 294 | 17001 | prepared, **not executed** |

- Donor tag source: the same-genome donor `A0A1G6VLS4` (Aquimonas voraii, 170 aa, signal 1–23, F5/8 type C domain protein), C-terminal 13 residues 158–170 = `VFADGFEGDAAVP`. Its 7-mer `VFADGFE` is the **most common** strict motif in the Aquimonas proteome (9 of 60 strict tags), reducing single-variant cherry-picking. One donor, one 13-aa short tag: no claim of representing the 60-tag repertoire.
- For the two executed jobs, the AF3 `*_job_request.json` in the output folder matches the `inputs/` JSON exactly (name, seed, chain sequences and lengths; `results/verified_numbers.json → job_checks`).

### 2.3 Recomputation of all 10 models

All metrics were recomputed from the raw AF3 outputs (summary_confidences_*.json, full_data_*.json, model_*.cif, `*_job_request.json`, `templates/`) by `scripts/01_analyze_af3_10models.py`:

- **ipTM / pTM / ranking_score / has_clash / fraction_disordered / chain_iptm / chain_ptm**: verbatim from `summary_confidences_*.json`.
- **Cross-chain PAE minimum (Å)**: minimum of the 259×13 off-diagonal token block of the token-level PAE matrix in `full_data_*.json`, in both directions (`PAE[A, B]`, primary, and `PAE[B, A]`). `summary_confidences["chain_pair_pae_min"]` carries the same minima to ~0.05 Å precision; both stored.
- **pLDDT**: mean over Cα atoms (mmCIF `B_iso_or_equiv`): socket chain A (259 Cα), tag chain B (13 Cα; min/max), all residues (272).
- **Interface**: minimum heavy-atom distance between chain B and chain A; number and list of chain-A residues with any heavy atom ≤ 4.5 Å from chain B (pocket contact residues); chain-B residues ≤ 4.5 Å from chain A; backbone N/O atom pairs between B and A ≤ 3.5 Å (H-bond proxy).
- **Tag backbone**: β-extended interior residue (2–12) when −160° ≤ φ ≤ −50° and 100° ≤ ψ ≤ 180°.
- **Pocket overlap**: reference pocket = the 31 chain-A contact residues of NAT model 0 (mature numbering; full-length numbering = mature + 22). Overlap = |pocket(model) ∩ pocket(NAT m0)| and % of 31; 5×5 NAT×SHF matrices of counts, % of the NAT_i pocket and Jaccard index; consensus pocket = residues contacted in ≥ 3 of 5 models of a run.
- **Kabsch Cα RMSD** (SVD rigid-body fit, no reflection): within-run 5×5 over all 272 Cα and over 259 socket Cα; tag pose deviation = 13 tag Cα RMSD after superposing the model's 259 socket Cα onto the run's m0 socket; tag centroid shift in that frame; cross-run NAT_i vs SHF_j tag pose deviation.
- **Template hits**: entries of `templates/*_query_to_hit.json` with PDB entry ids read from the matching template CIF header (`data_XXXX`).

### 2.4 Software

Python 3.12 · numpy 2.5.4 · pandas 3.1.2 · matplotlib 3.11.2 · Biopython 1.89 · ReportLab 5.1.0 · PyMuPDF 2.1. Reproduce: see §6.

---

## 3. Results

### 3.1 Phase 1 re-verification: exact operon, conserved three-gene cassette (Figure 3A)

| Genome (assembly) | Contig | 1) Socket (dockerin) | 2) DUF4189 partner / cohesin-like | 3) Large ASH-domain protein | Gaps (bp) | Strand |
| --- | --- | --- | --- | --- | --- | :---: |
| *Ahniella affigens* (`GCF_003015185.1`) | `NZ_CP027860.1` | `WP_146151713.1` · 288 aa · 538,902–539,768 | `WP_106889956.1` · 145 aa · 539,786–540,223 | `WP_106889957.1` · 681 aa · 540,241–542,286 | 17, 17 | + |
| *Aquimonas voraii* (`GCF_900101825.1`) | `NZ_FNAG01000009.1` | `WP_143006680.1` (= `A0A1G6YD17`) · 281 aa · 76,900–77,745 | `WP_091243787.1` · 139 aa · 77,765–78,184 | `WP_143006681.1` · 434 aa · 78,224–79,528 | 19, 39 | + |
| *Chiayiivirga flava* (`GCF_014202825.1`) | `NZ_JACHHP010000001.1` | `WP_183959838.1` · 257 aa · 1,009,101–1,009,874 | `WP_183959837.1` (= `A0A7W8FZL3`) · 160 aa · 1,008,595–1,009,077 | `WP_183959836.1` · 420 aa · 1,007,307–1,008,569 | 23, 25 | − |

- The *A. affigens* span is **538,902–542,286 = 3,385 bp**, the exact coordinates stated in the conjecture. All three genes are contiguous (+ strand in *A. affigens* and *A. voraii*; − strand in *C. flava*), gaps 17–39 bp.
- Pairwise BLOSUM62 local alignment detects homology for every cassette position in all three pairwise comparisons. Recomputed identity (% of alignment columns; Biopython `PairwiseAligner`, local, open −10, extend −0.5): **socket 34.6–41.8 %**, **partner 20.6–29.4 %**, **large protein 23.4–38.3 %**. The Phase 1 audit reported 38.4–43.6 %, 21.1–32.1 % and 32.0–42.2 % respectively (with 263 / 250 aa aligned for the socket pairs, 137 / 133 / 122 aa for the partner pairs and 415 / 409 / 400 aa for the large-protein pairs); the absolute percentages depend on gap-penalty settings, but every pair is clearly homologous, and the qualitative synteny conclusion is unchanged.
- **Caveat:** three genomes only; no genome-wide preservation rate over the 536 sockets was computed. The "cohesin-like" partner is annotated as **DUF4189** in *A. affigens* (no canonical Pfam cohesin PF00963 annotation). Large protein surface-anchor function is a hypothesis, not tested.

### 3.2 UniProt deletions and the "87 tagged genes" non-reproduction (Figure 3B–C)

| Accession | UniProt status (2026-12-27) | Organism (AFDB) | AFDB v6 length (aa) | AFDB mean Cα pLDDT |
| --- | --- | --- | ---: | ---: |
| `A0A7C5G353` | **Inactive — DELETED** (Not part of a reference proteome) | Chromatiales bacterium | 496 | 68.6 |
| `D9PLQ0` | **Inactive — DELETED** | sediment metagenome | 267 | 69.2 |
| `A0A0Q9L7W7` | **Inactive — DELETED** | Arthrobacter sp. Soil736 | 463 | 87.4 |
| `A0A357KMR9` | **Inactive — DELETED** | Gammaproteobacteria bacterium | 428 | 85.3 |
| `A0A1G6YD17` | active (TrEMBL) | Aquimonas voraii | 281 | 82.5 |
| `A0A7W8FZL3` | active (TrEMBL) | Chiayiivirga flava | 160 | 83.2 |

- **4/6 links in the conjecture are dead in UniProt**, but the AlphaFold DB v6 mmCIF models (`AF-<acc>-F1-model_v6.cif`) still serve sequence and coordinates; lengths match the AFDB API `uniprotStart/End` exactly. The conjecture's structural examples cannot be re-checked through the UniProt page, only through AlphaFold DB.
- **87 tagged genes is not reproduced.** In the *A. affigens* proteome (4,590 sequences), the strict 7-mer `[ILVMF]F.[DN]G[FY]E` within 19 residues of a stop gives **51** (51 unique proteins), the loose `F..G[FY][ED]` gives **69**. The conjecture states it scored motifs with a **nine-position matrix trained on whole domains** without publishing the matrix, so 87 cannot be reproduced from public data — a **reproducibility gap**, not proof of error. *A. voraii*: 60 strict / 77 loose; *C. flava*: 54 strict / 66 loose. All three genomes carry an annotated exosortase H (e.g. *A. affigens* `WP_106891407.1`), consistent with the conjecture's alternative C-terminal sorting-signal caveat.

### 3.3 AF3 10-model comparison — confidence, pLDDT and PAE (Figure 1; Table 2)

**Table 2. AF3 two-run, 10-model summary (each run: one seed, five models; ranges across models; `scripts/01_analyze_af3_10models.py`).**

| Metric | NAT — native tag `VFADGFEGDAAVP` (17002) | SHF — shuffled tag `GAVDFAPFEDGVA` (17003) | Paired Δ (NAT − SHF) |
| --- | --- | --- | --- |
| **ipTM** | **0.45–0.61** (mean **0.514**; m0 0.61) | **0.39–0.50** (mean **0.462**; m0 0.50) | +0.11, +0.03, +0.03, +0.03, +0.06 (5/5 higher); mean **+0.052** |
| pTM | 0.92–0.93 | 0.92 (all 5) | +0.002 |
| Cross-chain PAE minimum, A→B (Å) | **3.20–6.00** (mean 4.24) | **5.30–5.60** (mean 5.38) | −2.1, −2.1, −0.8, −1.4, +0.7 (4/5 lower); mean **−1.14** |
| Cross-chain PAE minimum, B→A (Å) | 4.70–7.50 (mean 5.86) | 7.00–9.20 (mean 7.58) | mean −1.72 |
| Mean PAE A→B (Å) | 8.27–10.95 (mean 9.59) | 9.60–12.23 (mean 10.18) | mean −0.59 |
| A→B token pairs with PAE < 8 Å (of 3,367) | 729–1,700 (mean 1,348) | 245–900 (mean 743) | mean +605 |
| **Tag pLDDT (Cα mean)** | **49.33–63.39** (mean **54.19**; m0 63.39) | **44.41–51.96** (mean **48.50**; m0 51.96) | +11.43, +4.62, +2.54, +4.94, +4.92 (5/5 higher); mean **+5.69** |
| Socket pLDDT (Cα mean, 259 aa) | 96.54–96.98 | 96.07–96.50 | mean +0.46 |
| All-residue pLDDT (Cα mean) | 94.30–95.37 | 93.60–94.26 | mean +0.70 |
| Interface min heavy-atom distance (Å) | 1.62–2.67 | 2.20–2.59 | — |
| Socket contact residues ≤ 4.5 Å | 22–31 (mean 26.2; m0 **31**) | 21–29 (mean 25.0; m0 23) | mean +1.2 (mixed) |
| Tag contact residues ≤ 4.5 Å (of 13) | 8–13 (mean 10.8) | 10–12 (mean 10.8) | mean 0.0 |
| **Backbone H-bond proxy (N/O ≤ 3.5 Å)** | **5–9** (mean 6.6) | **2–5** (mean 2.8) | +2, +6, +4, +4, +3 (5/5 higher); mean **+3.8** |
| β-extended interior residues (of 11) | 4–7 (mean 5.8) | 3–8 (mean 6.6) | mean −0.8 |
| ranking_score | 0.57–0.70 | 0.52–0.61 | mean +0.042 |
| has_clash · fraction_disordered | 0.0 · 0.05 (all) | 0.0 · 0.05 (all) | — |

- **Modest but consistent native advantage.** ipTM, tag pLDDT and backbone H-bond proxy are higher in the native run in **5/5** model pairs; PAE minimum is lower in **4/5** (NAT m4, the weakest NAT model, has PAE 6.00 Å, worse than all SHF models). The best NAT model (m0) is the only model above ipTM 0.6.
- **Low-confidence regime.** All ten ipTM values are < 0.8, and all tag pLDDT values (44.4–63.4) are < 70; the socket fold is highly confident (pLDDT 96–97, pTM 0.92–0.93) and effectively identical between runs. AF3 is confident about the socket, not about where or whether the 13-residue tag binds.
- **Direction asymmetry.** PAE from socket to tag (A→B) is lower than tag to socket (B→A) in every model (e.g. NAT m0 3.20 vs 4.70 Å), as expected when the large chain is the confident context.

### 3.4 Pocket contacts and overlap — the shuffled tag enters the same patch (Figure 2; Table 3)

**Table 3. Pocket contact overlap (contact = socket heavy atom ≤ 4.5 Å from the tag).**

| Run / model | Pocket size (res) | Shared with NAT m0 pocket (of 31) | % of 31 | Jaccard vs NAT m0 | Overlap with NAT consensus (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| NAT m0 | **31** | 31 | 100.0 | 1.000 | 85.7 |
| NAT m1 | 25 | 22 | 71.0 | 0.647 | 89.3 |
| NAT m2 | 25 | 19 | 61.3 | 0.514 | 82.1 |
| NAT m3 | 28 | 22 | 71.0 | 0.595 | 92.9 |
| NAT m4 | 22 | 19 | 61.3 | 0.559 | 78.6 |
| **SHF m0** | 23 | **18** | **58.1** | 0.500 | 75.0 |
| **SHF m1** | 27 | **21** | **67.7** | 0.568 | 85.7 |
| **SHF m2** | 29 | **22** | **71.0** | 0.579 | 89.3 |
| **SHF m3** | 25 | **22** | **71.0** | 0.647 | 85.7 |
| **SHF m4** | 21 | **16** | **51.6** | 0.444 | 67.9 |

- **The NAT m0 reference pocket (31 residues; full-length numbering)** is 23–30, 42–47, 51–53, 61–64, 72–80, 182 and 194–201 — i.e. a surface patch built from the mature N-terminus, two central loops and a C-flank. (Mature numbering: 1–8, 20–22, 24–25, 29, 31, 39–42, 50, 52, 54–55, 58, 160, 172–173, 175–179.)
- **The shuffled tag contacts the same patch.** Across the 5×5 NAT×SHF overlap matrix the fraction of the NAT_i pocket shared with SHF_j is **51.6–96.0 %** (diagonal NAT m0 row: 58.1, 67.7, 71.0, 71.0, 51.6 %; counts 16–22 of 31); Jaccard 0.444–0.808. Notably the **within-native** overlap (NAT m1–m4 vs m0) is **61.3–71.0 %** — barely above the shuffled overlap. The SHF consensus pocket (≥ 3/5 models, 25 residues) shares **24** residues with the NAT consensus (28 residues); the NAT m0 pocket residues are contacted by SHF in the same three regions (N-term, central loop cluster full 42–83, C-flank full 181–202; Figure 2C).
- **Interpretation.** AF3 places a 13-residue tag (native or shuffled) on the same socket surface patch with comparable contact residue sets. **AF3 alone does not establish pocket-position specificity of the native tag.** The contact patch is large, and the tag pose is not fixed (next section).

### 3.5 Convergence — the socket is rigid, the tag pose is not (Figure 1F)

| Measure | NAT (m0 reference) | SHF (m0 reference) |
| --- | --- | --- |
| Socket Cα RMSD within run (259 Cα, 5×5 off-diagonal) | 0.28–0.44 Å | 0.29–0.55 Å |
| Full-complex Cα RMSD within run (272 Cα, 5×5) | 0.84–5.10 Å | 0.81–3.98 Å |
| Tag pose Cα RMSD to run m0 after socket fit (Å) | 0.0, 9.9, 22.5, 13.7, 23.8 | 0.0, 5.3, 6.0, 6.6, 18.2 |
| Tag centroid shift to run m0 after socket fit (Å) | 0.0, 6.0, 14.3, 8.4, 15.1 | 0.0, 1.9, 0.6, 0.9, 1.4 |
| Cross-run tag pose Cα RMSD (NAT_i vs SHF_j, socket fit) | 6.96–22.03 Å (mean 12.87 Å) | — |

- The socket fold is identical across all 10 models (0.28–0.55 Å), whereas the 13-residue tag samples multiple poses. The SHF models m0–m3 are comparatively converged on one pose (centroid shift ≤ 1.9 Å; m4 is an outlier at 18.2 Å pose RMSD); NAT models sample a wider range (centroid shift 6.0–15.1 Å from m0). Different models attribute the same surface patch to the tag in different orientations — the pocket-overlap counts should be read as "same surface patch", not "same binding pose".
- Template hits were present for the tag chains in both runs (NAT chain B: 6CGR, 1RM8; SHF chain B: 1D5W, 5NKZ, 2MXZ) and identical socket templates (2Y3N, 1DAQ, 2MTE, 2CCL) — i.e. this is not a template-free, symmetric test of de novo peptide docking.

### 3.6 Template-hit and structure context

- Socket templates in both jobs: **2Y3N** (type II cohesin–dockerin domain from *Bacteroides cellulosolvens*, the same PDB entry checked in Phase 1), 1DAQ, 2MTE, 2CCL.
- Tag templates: NAT — **6CGR** (cryo-EM; hit 0 covers 12/13 query residues), **1RM8**; SHF — **1D5W**, **5NKZ**, **2MXZ**.
- AF3 chain A (mature 23–281) superposes on the AlphaFold DB v6 model of `A0A1G6YD17` (residues 23–281) with Cα RMSD 1.83–1.94 Å (max local deviation 13.6–14.0 Å at the termini, mature residues 1–2 and 258–259) — the core fold matches; terminal segments differ between AF3 (with tag) and the monomeric AFDB model. We did not perform a full domain-level Foldseek comparison against PDB 8Q2A (no Foldseek/TM-score recomputation in this package).

---

## 4. Discussion

### 4.1 What the computation supports

1. **Phase 1 sequence audit is reproducible.** The *A. affigens* operon coordinates (538,902–542,286; 3,385 bp) are exact; the 3-gene cassette (socket → DUF4189 partner → large ASH-domain protein) is preserved in *A. voraii* and *C. flava* with the same order/orientation and 17–39 bp gaps. These observations support the conjecture's genome-context claim (C5) and extend it (partner + large protein, not only a cohesin neighbour).
2. **Four of six cited UniProt links are dead** but AlphaFold DB v6 still serves the models; 87 tagged genes is not reproducible from the released information (strict 51 / loose 69). Both are **reproducibility findings**, not refutations of the conjecture's biology.
3. **AF3 gives the native tag a small, consistent confidence advantage** over a composition-matched shuffle: mean ipTM +0.052 (5/5), tag pLDDT +5.69 (5/5), backbone H-bond proxy +3.8 (5/5), PAE minimum −1.14 Å (4/5). This is compatible with a sequence preference of the socket surface for the native `IFxDGFE`-like tag, as the conjecture proposes.
4. **Falsifiable predictions.** (i) *Binding/affinity*: purified mature socket (residues 23–281) with synthetic `VFADGFEGDAAVP` versus `GAVDFAPFEDGVA` (and additional tags of the 60-tag Aquimonas set) in ITC/SPR or pull-down; a native-specific ΔΔG would separate them where AF3 cannot. (ii) *Pocket mutagenesis*: alanine substitution of the shared contact patch (e.g. full-length 24–30, 59–64, 74–80, 195–201) should reduce binding if the strand-complementation model is right. (iii) *Pose convergence*: a symmetric, template-free AF3/ESMFold comparison over multiple tags (short/long, native/shuffled/reversed), with replicate seeds per tag, would test whether the small ipTM gap is robust and whether any tag yields a converged pose.
5. **Not supported:** binding, affinity, in vivo anchoring, or the conjecture's genome-wide statistics (199,214 genomes, 546 sockets, 478 with tags, 21,187 motifs, 12,769/61, 6,887/34, 33/34, 14/17, 0/48, TM 0.71/0.38/0.65). These are **[미확인]** here.

### 4.2 What fails as evidence — self-falsification

- **The shuffled tag is not rejected by AF3.** In all five SHF models, the shuffled 13-residue tag occupies the same socket surface patch as the native tag (16–22 of 31 NAT m0 pocket residues shared, 51.6–71.0 %; Jaccard 0.444–0.808), with ipTM 0.39–0.50 (m0 0.50) and backbone H-bond proxy 2–5. The overlap is only marginally below the within-native overlap (61.3–71.0 %). **AF3 confidence metrics, interface contacts and pocket overlap cannot establish native-tag specificity.**
- **Low confidence overall.** Every ipTM is < 0.8 and every tag pLDDT < 70; the native ipTM range 0.45–0.61 is in AF3's low-confidence band. The confidence gap between NAT and SHF (+0.052 mean ipTM; +5.7 pLDDT; −1.1 Å PAE) is small and lies within that regime.
- **No pose convergence.** After socket superposition, tag Cα poses differ by 6.0–23.8 Å within a run and 7.0–22.0 Å across runs. "Same pocket" therefore means the same broad surface patch, not the same strand-complementation geometry.
- **Template asymmetry.** Both tag chains received structure templates (different sets: 6CGR/1RM8 vs 1D5W/5NKZ/2MXZ), so the comparison is not a symmetric de novo test. The socket templates were identical.
- **One donor, one short tag, one seed per job.** The native tag is the most frequent Aquimonas motif (`VFADGFE`), but only one 13-aa short tag was tested; five models per job share one seed (not independent biological replicates); the shuffled control is a composition-matched sequence, not a non-binding peptide.

### 4.3 Relation to prior work and context

- **Conjecture #170** (Anthropic, Version 3, 2026-12-17) [1] supplies the genome-wide statistics and the ESMFold2 co-folding results; this package does not recompute those.
- **PDB 8Q2A** — TtX122B (`TERTU_2913`, *Teredinibacter turnerae*), the jelly-roll reference whose first β-strand (residues 39–50) the socket is proposed to lack [1]. **PDB 2Y3N** — type II cohesin–dockerin domain from *Bacteroides cellulosolvens*, one of the AF3 socket templates here. **PDB 3ZYP** — Cip1; **6SXT** — GH54 α-L-arabinofuranosidase; **2Y3N** was checked in Phase 1 as the cohesin–dockerin reference.
- **DUF4189** (Pfam PF13827) is the annotated domain of the *A. affigens* 145-aa partner `A0A2P1PMH6`; the conjecture calls it "cohesin-like". Canonical cohesin (PF00963) annotation is absent for this partner.
- **Exosortase H** is annotated in all three genomes; canonical exosortase H target architecture (IPTLxxWG motif + TM helix + basic cluster) does not match the short 7–13-aa C-terminal tags that end at/near the stop codon, but a sorting-signal role cannot be excluded before experiment.

---

## 5. Limitations and self-falsification

| # | Limitation · self-falsification |
| --- | --- |
| 1 | **The shuffled tag docks the same patch.** SHF models share 16–22 of 31 NAT m0 pocket residues (51.6–71.0 %; Jaccard 0.444–0.808) with ipTM up to 0.50; within-NAT overlap is 61.3–71.0 %. AF3 therefore gives **no pocket-position specificity** to the native tag; all statements about specificity are withdrawn unless supported by experiment. |
| 2 | **Low confidence.** All ten ipTM < 0.8 (NAT 0.45–0.61; SHF 0.39–0.50) and all tag pLDDT < 70 (NAT 49.3–63.4; SHF 44.4–52.0). The NAT−SHF gap is small (mean ipTM +0.052; tag pLDDT +5.69; PAE −1.14 Å; H-bond +3.8) and the weakest NAT model (m4, ipTM 0.45, PAE 6.00 Å) is worse than all SHF models on PAE. |
| 3 | **No pose convergence.** Socket Cα RMSD within run 0.28–0.55 Å, but tag pose Cα RMSD after socket fit is 0–23.8 Å (NAT) and 0–18.2 Å (SHF); cross-run NAT vs SHF tag pose 7.0–22.0 Å. The pocket-overlap metric measures a shared surface patch, not a shared binding mode. |
| 4 | **In vitro binding is untested.** AF3 is a structural-compatibility prediction, not binding, affinity or functional evidence. No wet-lab experiment was done. |
| 5 | **Five models per job share one seed** (17002 / 17003) and are not independent biological replicates; all "5/5" counts are technical, within one seed. |
| 6 | **Template-informed comparison.** Tag chains had AF3 templates in both runs (NAT: 6CGR, 1RM8; SHF: 1D5W, 5NKZ, 2MXZ), with different template sets; the comparison is not a symmetric, template-free de novo test. |
| 7 | **One donor, one short tag.** The native tag `VFADGFEGDAAVP` is the C-terminal 13 residues of the same-genome donor `A0A1G6VLS4` (most common strict motif, 9/60 in Aquimonas), but only one 13-aa tag and one shuffled control were tested; no long tag, no reversed tag, no other motif variant, and the prepared full-length (signal-peptide-containing) input was not run. |
| 8 | **Phase 1 scope.** The three-genome synteny covers only three genomes (536 sockets not surveyed genome-wide); the "cohesin-like" partner is annotated DUF4189; the large protein's anchor function is hypothetical. The Phase 1 reported BLOSUM62 identities (38.4–43.6 %, 21.1–32.1 %, 32.0–42.2 %) differ from the re-alignment here (34.6–41.8 %, 20.6–29.4 %, 23.4–38.3 %) because of alignment settings; only the homology call is robust. |
| 9 | **Conjecture's genome-wide statistics are [미확인]**: 199,214 GTDB genomes, 546 sockets, 478 with tags, 250/198,668, 21,187/421 motifs, 12,769/61, 6,887/34, 17/20, 33/34, 14/17, 0/48, TM-scores 0.71/0.38/0.65 and Foldseek alignments were not recomputed; the 9-position scoring matrix is not public, so "87 tagged genes" cannot be reproduced. |
| 10 | **Scoped "0 teams" statement.** Searches on 2026-12-27 covered Zenodo (snapshot; direct API re-query blocked by Cloudflare 403), GitHub, Europe PMC, OpenAlex, Crossref, PostPrint and cached general web; X was not searched [미확인]. This is not a priority claim; 270-conjecture meta-audits exist and are acknowledged. |
| 11 | **Model limitations.** Static single-frame AF3 has no solvent, ions, pH or dynamics; AF3 reports neither ΔΔG nor affinity; the mature construct omits the signal peptide (1–22); the tag is a 13-residue peptide at a free chain terminus. |

---

## 6. Data and code availability

- Package: `publish/socket170-jelly-roll-audit/` — `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `README.md`, `CITATION.cff`, `NOTICE.md`, `LICENSE` (MIT), `LICENSE-DATA` (CC BY 4.0), `terms_of_use.md`, `inputs/`, `scripts/`, `results/`, `figures/`.
- **Inputs**: 3 AF3 job-request JSONs (seeds 17001–17003), `socket170_sequences_verified.fasta` (16 sequences with SHA-256 in headers), `socket170_metadata.json`, `README_inputs.md`, `PHASE1_AUDIT_2026-12-27.md`.
- **Results**: `af3_10model_table.csv` / `.json` (10 rows + contact residue lists + 5×5 overlap matrices + Kabsch matrices + template hits), `af3_summary.json`, `verified_numbers.json` (headline numbers, SHA-256 of the two tables, job checks), `phase1_verification.json`.
- **Raw AF3 outputs are not redistributed** (AlphaFold Server Output Terms of Use); `scripts/01_analyze_af3_10models.py` defaults to `../../../research/socket-170` (`--af3-root` to override).

**Reproduction**

```
cd publish/socket170-jelly-roll-audit
python3 scripts/00_verify_phase1.py          # needs research/socket-170/raw (public records, not redistributed)
python3 scripts/01_analyze_af3_10models.py    # needs research/socket-170/af3_mature_{native,shuffled}
python3 scripts/02_make_fig1_af3_native_vs_shuffled_10models.py
python3 scripts/03_make_fig2_pocket_overlap_and_contacts.py
python3 scripts/04_make_fig3_socket170_cassette_and_audit_summary.py
python3 scripts/05_build_ko_pdf.py
```

Requirements: Python 3.12, `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `biopython>=1.80`, `reportlab>=4.0`, `pymupdf>=1.24`.

---

## 7. References

[1] Anthropic. *Claude Conjectures — Conjecture #170: A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins.* Version 3, released 17 December 2026, status conjecture/Open. <https://conjectures.claude.com/genome-gazing/170> (content_sha256 3caf5ce0cc9c141b6f18b68bfadd18cd23b62f4d3d8cc7fa4b92b8a0552595e9; index revision 1797962665).

[2] UniProt Consortium. UniProtKB records `A0A1G6YD17` (*Aquimonas voraii*, dockerin domain-containing protein, 281 aa, Signal 1–22, Chain 23–281), `A0A1G6VLS4` (Aquimonas voraii, 170 aa, C-terminal 13 aa `VFADGFEGDAAVP`), `A0A7W8FZL3` (*Chiayiivirga flava*, 160 aa); Inactive/DELETED records `A0A7C5G353`, `D9PLQ0`, `A0A0Q9L7W7`, `A0A357KMR9` ("Not part of a reference proteome"). Accessed 2026-12-27.

[3] AlphaFold DB (DeepMind / EMBL-EBI). Models `AF-A0A1G6YD17-F1-model_v6.cif`, `AF-A0A1G6VLS4`-related donors, `AF-A0A7W8FZL3-F1-model_v6.cif`, `AF-A0A7C5G353-F1-model_v6.cif`, `AF-D9PLQ0-F1-model_v6.cif`, `AF-A0A0Q9L7W7-F1-model_v6.cif`, `AF-A0A357KMR9-F1-model_v6.cif`. Version 6. Accessed 2026-12-27.

[4] NCBI RefSeq genomes `GCF_003015185.1` (*Ahniella affigens*, chromosome `NZ_CP027860.1`), `GCF_900101825.1` (*Aquimonas voraii*, scaffold `NZ_FNAG01000009.1`), `GCF_014202825.1` (*Chiayiivirga flava*, scaffold `NZ_JACHHP010000001.1`); GFF and protein FASTA. Accessed 2026-12-27.

[5] PDB 8Q2A — TtX122B, a domain of unknown function from *Teredinibacter turnerae* protein TERTU_2913; PDB 2Y3N — type II cohesin–dockerin domain from *Bacteroides cellulosolvens* (RCSB metadata, accessed 2026-12-27); PDB 3ZYP (Cip1), 6SXT (GH54 α-L-arabinofuranosidase) as cited in [1].

[6] Google DeepMind / Isomorphic Labs. AlphaFold Server Output Terms of Use. <https://alphafoldserver.com/output-terms> (included as `terms_of_use.md`).

[7] Jumper, J. et al. Highly accurate protein structure prediction with AlphaFold. *Nature* **596**, 583–589 (2021).

[8] Abramson, J. et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. *Nature* **630**, 493–500 (2024).

[9] Phase 1 audit (this laboratory): `inputs/PHASE1_AUDIT_2026-12-27.md` — Claude Conjecture #170 socket jelly-roll Phase 1 sequence audit (operon, 3-genome synteny, UniProt/AFDB status, tag counts, AF3 input preparation).

---

## Appendix A. Per-model AF3 table (10 models)

All values recomputed from raw AF3 output (`results/af3_10model_table.csv`). NAT = mature socket (259 aa) + `VFADGFEGDAAVP` (seed 17002); SHF = mature socket + `GAVDFAPFEDGVA` (seed 17003). Å; pLDDT = Cα mean; PAE min = minimum of the 259×13 token block `PAE[A, B]`; contacts = chain-A residues ≤ 4.5 Å heavy atom from the tag; HB = tag–socket backbone N/O atom pairs ≤ 3.5 Å; β = β-extended interior tag residues (of 11); overlap = shared with the NAT m0 pocket (31 residues); pose RMSD/centroid = tag Cα deviation from the run's m0 after 259-Cα socket superposition.

| Run | m | ipTM | pTM | PAE A→B (Å) | Tag pLDDT | Socket pLDDT | Min heavy dist (Å) | Pocket res | Tag contacts | HB | β-ext | Overlap vs NAT m0 | Pose RMSD to m0 (Å) | Centroid shift (Å) | rank |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: |
| NAT | 0 | 0.61 | 0.93 | 3.20 | 63.39 | 96.98 | 2.04 | 31 | 13 | 7 | 7/11 | 31 (100.0 %) | 0.00 | 0.00 | 0.70 |
| NAT | 1 | 0.52 | 0.92 | 3.50 | 53.95 | 96.85 | 2.67 | 25 | 8 | 9 | 4/11 | 22 (71.0 %) | 9.88 | 6.00 | 0.63 |
| NAT | 2 | 0.50 | 0.92 | 4.60 | 52.16 | 96.69 | 1.85 | 25 | 11 | 6 | 7/11 | 19 (61.3 %) | 22.48 | 14.27 | 0.61 |
| NAT | 3 | 0.49 | 0.92 | 3.90 | 52.11 | 96.54 | 2.45 | 28 | 11 | 6 | 6/11 | 22 (71.0 %) | 13.65 | 8.43 | 0.60 |
| NAT | 4 | 0.45 | 0.92 | 6.00 | 49.33 | 96.56 | 1.62 | 22 | 11 | 5 | 5/11 | 19 (61.3 %) | 23.75 | 15.13 | 0.57 |
| SHF | 0 | 0.50 | 0.92 | 5.30 | 51.96 | 96.31 | 2.20 | 23 | 10 | 5 | 8/11 | 18 (58.1 %) | 0.00 | 0.00 | 0.61 |
| SHF | 1 | 0.49 | 0.92 | 5.60 | 49.33 | 96.14 | 2.20 | 27 | 12 | 3 | 7/11 | 21 (67.7 %) | 5.33 | 1.89 | 0.60 |
| SHF | 2 | 0.47 | 0.92 | 5.40 | 49.62 | 96.50 | 2.40 | 29 | 11 | 2 | 7/11 | 22 (71.0 %) | 6.00 | 0.64 | 0.59 |
| SHF | 3 | 0.46 | 0.92 | 5.30 | 47.17 | 96.32 | 2.59 | 25 | 10 | 2 | 3/11 | 22 (71.0 %) | 6.64 | 0.88 | 0.58 |
| SHF | 4 | 0.39 | 0.92 | 5.30 | 44.41 | 96.07 | 2.31 | 21 | 11 | 2 | 8/11 | 16 (51.6 %) | 18.15 | 1.42 | 0.52 |

Additional per-model values: PAE B→A — NAT 4.70, 5.00, 6.00, 6.10, 7.50 Å; SHF 7.00, 7.30, 7.30, 7.10, 9.20 Å. Mean PAE A→B — NAT 8.27, 9.44, 9.77, 9.53, 10.95 Å; SHF 9.60, 9.63, 9.73, 9.70, 12.23 Å. A→B pairs with PAE < 8 Å (of 3,367) — NAT 1700, 1609, 1289, 1413, 729; SHF 900, 869, 885, 818, 245. Tag pLDDT min–max — NAT 52.62–80.84, 34.82–76.94, 36.22–69.78, 36.22–70.94, 40.12–59.48; SHF 42.92–61.84, 40.82–58.64, 38.02–62.24, 32.82–61.34, 36.42–54.94. has_clash 0.0 and fraction_disordered 0.05 in all 10 models.

## Appendix B. Claim-by-claim verdict

| Conjecture claim [1] | Tested here | Result | Verdict |
| --- | --- | --- | --- |
| C1: 546 sockets among 199,214 genomes; 478 with ≥ 3 tags; 250/198,668 socket-less | Not recomputed (GTDB genome-wide) | — | **[미확인]** |
| C2: tags concentrate ≤ 19 residues from stop; median 36; export signal 76 %; 17/20 contrast | Partly: tag counting in 3 genomes | strict/loose tags 51/69 (*A. affigens*), 60/77 (*A. voraii*), 54/66 (*C. flava*); genome-wide statistics not recomputed | 3-genome counts **confirmed**; genome-wide **[미확인]** |
| C3: socket–Trp / tag-length complementarity; coevolution z = 3.5 | Not recomputed | — | **[미확인]** |
| C4: socket = jelly-roll lacking first β-strand (8Q2A 39–50); ESMFold2 register 33/34, 14/17, controls 0/48; TM 0.71/0.38/0.65 | AF3 10-model native vs shuffled tag test; 6 cited accessions status | AF3: native tag slightly higher confidence (ipTM +0.052 mean, 5/5; pLDDT +5.69; PAE −1.14 Å; H-bond +3.8) but **shuffled tag docks same patch** (16–22/31, 51.6–71.0 %) and tag poses do not converge; 4/6 cited UniProt links DELETED (AFDB v6 recovered); ESMFold2/TM/Foldseek not recomputed | **AF3: weak native preference, no pocket specificity**; ESMFold2/TM **[미확인]** |
| C5: 325 unanchored / 42 SLH / 169 dockerin; 135/169 cohesin neighbour; exosortase H in tag-rich Xanthomonadales | 3-genome cassette + exosortase H | socket → DUF4189 partner → large ASH-domain protein in all 3 genomes (gaps 17–39 bp); exosortase H present in all 3; partner annotated DUF4189, not canonical cohesin | **3-genome observation confirmed**; 169-socket census **[미확인]** |
| C6: homologues with whole jelly-roll 771/3,744 vs 79/7,200; dockerin–cohesin tether model | Not computed | — | **[미확인]** |
| Conjecture-reported 87 tagged genes in *A. affigens* | Exact recount from RefSeq proteome | strict 51 / loose 69; 9-position matrix not released | **not reproduced** (reproducibility gap) |
| Prior independent audit | Public indexes 2026-12-27 | 0 dedicated teams (X not searched) | **0 teams, scoped; not a priority claim** |

## Appendix C. Glossary

| Term | Definition |
| --- | --- |
| Socket (jelly-roll socket) | Conjecture #170's proposed bacterial protein that has lost the first β-strand of a jelly-roll domain; the test protein is *Aquimonas voraii* `A0A1G6YD17` (281 aa; Signal 1–22; mature 23–281, 259 aa). |
| `IFxDGFE` tag | C-terminal motif of exported proteins proposed to complement the socket; strict 7-mer regex `[ILVMF]F.[DN]G[FY]E`; loose `F..G[FY][ED]`. |
| Native tag (NAT) | `VFADGFEGDAAVP` — C-terminal 13 residues (158–170) of the same-genome donor `A0A1G6VLS4`; motif `VFADGFE` is the most common strict motif in Aquimonas (9/60). |
| Shuffled tag (SHF) | `GAVDFAPFEDGVA` — composition-matched shuffle (V2 F2 A3 D2 G2 E1 P1), no strict/loose motif, not the reverse sequence. |
| AF3 / ipTM / pTM / PAE / pLDDT | AlphaFold Server (AlphaFold 3); interface predicted TM-score / predicted TM-score / predicted aligned error (Å) / per-residue confidence (Cα mean). AF3 ipTM > 0.8 = high confidence; tag pLDDT < 70 = low confidence. |
| Cross-chain PAE minimum | Minimum of the 259×13 token block `PAE[A, B]` (socket→tag) computed from `full_data.pae`; lower = better. `chain_pair_pae_min` in `summary_confidences` reports the same to ~0.05 Å. |
| Backbone H-bond proxy | Number of tag–socket backbone N/O atom pairs ≤ 3.5 Å. |
| Pocket contact residue | Socket residue with at least one heavy atom ≤ 4.5 Å from the 13-residue tag. |
| Pocket overlap | |pocket(model) ∩ pocket(NAT m0)| = 16–22 of 31 for SHF models (51.6–71.0 %); Jaccard 0.444–0.808. Consensus pocket = contacted in ≥ 3 of 5 models. |
| Kabsch Cα RMSD | SVD optimal rigid-body superposition (no reflection) of Cα atoms; socket 259 Cα within-run 0.28–0.55 Å; tag pose Cα RMSD after socket fit 0–23.8 Å. |
| β-extended tag residue | Interior tag residue (2–12) with −160° ≤ φ ≤ −50° and 100° ≤ ψ ≤ 180°. |
| DUF4189 | Pfam PF13827 domain of the *A. affigens* 145-aa partner `A0A2P1PMH6` (also `WP_106889956.1`); called "cohesin-like" in the conjecture. |
| Exosortase H | Sortase-like enzyme for C-terminal sorting of exported proteins; annotated in all three genomes. |
| [확인] / [미확인] | Recomputed/confirmed in this package / not reproducible from available public data (genome-wide GTDB statistics, ESMFold2, 9-position matrix, X search). |

---

*업데이트: 2026-12-27 14:00 KST · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · public preprint — GitHub Release v1.0.0 · Zenodo v1.0.0 Version DOI 10.5281/zenodo.25676541 (Concept DOI 10.5281/zenodo.25676540) · AF3-derived data subject to the AlphaFold Server Output Terms of Use*
