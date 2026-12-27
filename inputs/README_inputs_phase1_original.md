# #170 socket jelly-roll — AF3 입력 파일 (검증 완료 · 미제출)

> 업데이트: 2026-12-27 12:21 KST
> 이 폴더의 JSON은 모두 공개 데이터(UniProt · AlphaFold DB · NCBI RefSeq)에서 직접 검증해 만든 **AlphaFold Server v3** 입력입니다. **아직 제출·실행하지 않았습니다.**

## 1. 파일 목록

| 파일 | 체인 A (socket) | 체인 B (peptide) | 총 잔기 | 목적 |
| --- | --- | --- | ---: | --- |
| `af3_170_A0A1G6YD17_full_native.json` | A0A1G6YD17 full-length 1–281 (281 aa) | `VFADGFEGDAAVP` (13 aa) | 294 | 신호펩타이드 포함 민감도 확인 |
| `af3_170_A0A1G6YD17_mature_native.json` | A0A1G6YD17 mature 23–281 (259 aa) | `VFADGFEGDAAVP` (13 aa) | 272 | **1순위** — 신호펩타이드 제거 본 실험 |
| `af3_170_A0A1G6YD17_mature_shuffled.json` | A0A1G6YD17 mature 23–281 (259 aa) | `GAVDFAPFEDGVA` (13 aa) | 272 | **조성 동일 셔플 대조군** |

- 모든 파일은 `dialect: "alphafoldserver"`, `version: 3`, 각 파일에 작업 1건, 단백질 체인 2개(`count: 1`)입니다. 리간드·이온은 넣지 않았습니다.
- `modelSeeds`: full native `17001`, mature native `17002`, mature shuffled `17003`.

## 2. 서열 출처와 검증

### Socket — A0A1G6YD17 / WP_143006680.1 (Aquimonas voraii)
- 출처: UniProtKB `A0A1G6YD17` (active TrEMBL), AlphaFold DB `AF-A0A1G6YD17-F1-model_v6.cif`.
- 길이 281 aa. UniProt feature **Signal 1–22**, Chain 23–281.
- 성숙형(23–281, 259 aa)은 `EACNKNAWLGNQAAAAGAL...`로 시작합니다. `Cys25–Trp30`이 N-말단부에 있습니다.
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

## 3. 제출·해석 권장 순서

1. `af3_170_A0A1G6YD17_mature_native.json`
2. `af3_170_A0A1G6YD17_mature_shuffled.json`
3. `af3_170_A0A1G6YD17_full_native.json`

해석 시 사전에 정할 지표(예):
- peptid chain pLDDT 및 interface PAE(체인 간) < 10 여부
- tag가 AlphaFold DB socket 모델의 **빠진 첫 β-strand 자리**(마지막 strand 옆)에 들어가는지
- motif 잔기(`VFADGFE`)의 위치/register, 마지막 strand와의 β-sheet H-bond
- native vs shuffled의 pLDDT/PAE/interface 차이

**주의**: AF3 공동접힘은 구조적 적합성 테스트이며 결합·생체 내 기능 증명이 아닙니다. positive 결과도 공유 서열 유사성에 의한 strand complementation일 수 있으므로 shuffle 및 반전 대조가 함께 필요합니다.

## 4. JSON 스키마 예시

```json
[
 {
  "name": "socket170_A0A1G6YD17_mature_native",
  "modelSeeds": ["17002"],
  "sequences": [
   {"proteinChain": {"sequence": "<259 aa socket>", "count": 1, "useStructureTemplate": true}},
   {"proteinChain": {"sequence": "VFADGFEGDAAVP", "count": 1, "useStructureTemplate": true}}
  ],
  "dialect": "alphafoldserver",
  "version": 3
 }
]
```

## 5. 재현

```bash
cd research/socket-170
python3 scripts/make_inputs.py       # FASTA · AF3 JSON · metadata 재생성
python3 scripts/verify_socket170.py  # 입력·좌표·synteny·tag 개수 검증 (results/verification_summary.json)
```
