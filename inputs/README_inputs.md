# #170 socket jelly-roll — AF3 입력 파일과 실행 상태

**업데이트: 2026-12-27 13:47 KST** · Version 1.0.0

이 폴더의 JSON은 공개 데이터(UniProt · AlphaFold DB · NCBI RefSeq)에서 검증해 만든 **AlphaFold Server v3** 입력입니다. 이 패키지 빌드 시점에 **`mature_native` (seed 17002)와 `mature_shuffled` (seed 17003) 두 잡이 실행되어 각 5모델(총 10모델)** 의 원시 출력이 분석되었고, **`full_native` (seed 17001)는 준비만 되고 실행되지 않았습니다.**

## 1. 파일 목록

| 파일 | 체인 A (socket) | 체인 B (peptide) | 총 잔기 | 목적 | Seed | 상태 |
| --- | --- | --- | ---: | --- | --- | --- |
| `af3_170_A0A1G6YD17_full_native.json` | A0A1G6YD17 full-length 1–281 (281 aa) | `VFADGFEGDAAVP` (13 aa) | 294 | 신호펩타이드 포함 민감도 확인 | 17001 | 준비, **미실행** |
| `af3_170_A0A1G6YD17_mature_native.json` | A0A1G6YD17 mature 23–281 (259 aa) | `VFADGFEGDAAVP` (13 aa) | 272 | **본 실험 (NAT)** | 17002 | **실행, 5모델** |
| `af3_170_A0A1G6YD17_mature_shuffled.json` | A0A1G6YD17 mature 23–281 (259 aa) | `GAVDFAPFEDGVA` (13 aa) | 272 | **조성 동일 셔플 대조 (SHF)** | 17003 | **실행, 5모델** |

- 모든 파일은 `dialect: "alphafoldserver"`, `version: 3`, 각 파일에 작업 1건, 단백질 체인 2개(`count: 1`, `useStructureTemplate: true`). 리간드·이온 없음.
- 실행 두 잡의 AF3 `*_job_request.json` (name, seed, chain sequences, chain lengths)이 이 JSON들과 정확히 일치함이 `scripts/01_analyze_af3_10models.py`의 `job_checks`로 검증됩니다 (`results/verified_numbers.json`).

## 2. 서열 출처와 검증

### Socket — A0A1G6YD17 / WP_143006680.1 (Aquimonas voraii)
- 출처: UniProtKB `A0A1G6YD17` (active TrEMBL), AlphaFold DB `AF-A0A1G6YD17-F1-model_v6.cif`.
- 길이 281 aa. UniProt feature **Signal 1–22**, Chain 23–281.
- 성숙형(23–281, 259 aa)은 `EACNKNAWLGNQAAAAGAL...`로 시작하며 `Cys25–Trp30`이 N-말단부에 있습니다.
- AlphaFold DB 모델 평균 pLDDT 82.5 (1–50 구간 56.6, 51–100 구간 89.5, 101–150 구간 91.2, 151–200 구간 91.7, 201–250 구간 84.9, 251–281 구간 80.5).

### Donor tag — A0A1G6VLS4 / WP_091241287.1 (Aquimonas voraii, **같은 게놈**)
- UniProtKB active, 170 aa, **Signal 1–23**, Chain 24–170; F5/8 type C(discoidin) domain-containing protein.
- C-말단 13잔기 = `VFADGFEGDAAVP` (단백질 158–170번).
- 모티프 `VFADGFE`는 Aquimonas voraii 단백질체에서 strict 7-mer 검색 시 **9회**로 가장 흔한 변이형입니다.
- 같은 게놈의 strict C-말단 tag는 총 60개(loose `F..G[FY][ED]` 77개)입니다.

### 조성 동일 셔플 대조군
- 원 서열: `VFADGFEGDAAVP` — 조성 V2, F2, A3, D2, G2, E1, P1.
- 셔플: `GAVDFAPFEDGVA` — **같은 조성(13 aa, V2 F2 A3 D2 G2 E1 P1)**, 모티프 `[ILVMF]F.[DN]G[FY]E` 없음, `F..G[FY][ED]` 없음.
- 단순 역순이 아닙니다.

## 3. 검증 서열과 메타데이터
- `socket170_sequences_verified.fasta` — 검증 서열 16종 (헤더에 길이·SHA-256).
- `socket170_metadata.json` — 길이·SHA-256·좌표·tag 출처.
- `PHASE1_AUDIT_2026-12-27.md` — Phase 1 감사 보고서 (원문).
- `README_inputs_phase1_original.md` — Phase 1 시점의 입력 안내 (미제출 상태 기준, 역사 기록).

## 4. 해석 주의
**AF3 공동접힘은 구조적 적합성 테스트이며 결합·생체 내 기능 증명이 아닙니다.** 이 패키지의 결과에서 셔플 tag도 native tag와 같은 socket 표면 패치에 5/5 모델 모두 접촉(16–22/31 = 51.6–71.0 % 겹침)했으므로, AF3 신뢰도·접촉만으로 native tag 특이성을 주장하지 않습니다. 자세한 수치와 한계는 `MANUSCRIPT.md` / `MANUSCRIPT_KO.pdf` §3–§5를 보십시오.
