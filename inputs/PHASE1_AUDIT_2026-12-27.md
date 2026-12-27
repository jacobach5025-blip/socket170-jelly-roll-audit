# 🧬 Claude Conjecture #170 — naturally split jelly-roll "socket" 1단계 정밀 해부·AF3 준비

> **업데이트: 2026-12-27 12:21 KST**
> 작성: 길보다 1인 연구실 배경 조사 (Phase 1, 로컬 전용 — GitHub push·Zenodo·이메일·AF3 제출 없음)
> 원문: https://conjectures.claude.com/genome-gazing/170 — **Version 3** (`released_at 2026-12-17T16:20:40Z`), status `conjecture`, `is_work_active` 없음 → **Open**. 현재 사이트 index revision `1797962665`에서도 version 3 / status `conjecture` 확인. `[원문확인]`
> 태그: `[원문확인]` 사이트 원문·JSON 직접 확인 · `[API실측]` 공개 API 직접 호출 · `[계산]` 본 보고서 스크립트 재현 · `[선행검증]` 선행 감사가 보고한 값(직접 재현 안 함) · `[미확인]`

---

## 0. 한 줄 결론

**"#170은 여전히 전담 감사 0팀의 빈자리이고, Phase 1에서 재현성 허점 2개와 새로운 synteny 단서 1개를 찾았다. AF3 입력 3종은 제출 가능 상태로 준비됐다."**

- ① **선행 전담 감사 0팀** — 사이트 상태는 Open, GitHub·Europe PMC·OpenAlex·Crossref·PostPrint·웹 검색에서 #170 전담 데이터 감사를 찾지 못했다. 단, 270건 전체를 메타 수준으로 훑은 감사 3~4건은 별도로 존재한다. `[원문확인]` `[API실측]`
- ② **원문 후보 6개 중 4개의 UniProt 링크가 현재 삭제(DEAD) 상태** — `A0A7C5G353`, `D9PLQ0`, `A0A0Q9L7W7`, `A0A357KMR9`는 UniProt REST에서 `Inactive / DELETED (Not part of a reference proteome)`. AlphaFold DB 모델은 아직 제공되므로 서열·구조는 mmCIF에서 복구·검증했다. `[API실측]`
- ③ **A. affigens 기준 오퍼론은 정확히 재현** — `GCF_003015185.1` / `NZ_CP027860.1` **538,902–542,286**에 3개 유전자: (i) dockerin type I domain socket 후보 288 aa, (ii) DUF4189 partner 145 aa, (iii) ASH-domain 대형 단백질 681 aa(표면단백질 후보). 원문에 적힌 3,385 bp 구간과 정확히 일치한다. `[API실측]`
- ④ **A. affigens의 "87 tagged genes"는 정규식으로 재현되지 않았다** — strict 7-mer `[ILVMF]F.[DN]G[FY]E` 기준 51개, 느슨한 `F..G[FY][ED]` 기준 69개. 원문은 9-position scoring matrix를 썼지만 행렬을 공개하지 않았다. **원문 수치 오류라기보다 재현성 공백**이다. `[API실측]` `[계산]`
- ⑤ **3종 게놈 synteny 신규 관찰** — A. affigens뿐 아니라 `Aquimonas voraii`와 `Chiayiivirga flava`에서도 **dockerin-socket → 소형 DUF4189/cohesin-like partner → 대형 단백질(ASH-like, 표면단백질 후보)** 3유전자 오퍼론이 보존된다. 소켓 간 38.4–43.6%, partner 간 21.1–32.1%, 세 번째 단백질 간 32.0–42.2% 서열 동일성. `[계산]`
- ⑥ **AF3 입력 3종 준비 완료(미제출)** — `A0A1G6YD17` socket(full 281 / mature 259 aa) + 같은 게놈 donor tag `VFADGFEGDAAVP` (13 aa), 조성 동일 셔플 대조 `GAVDFAPFEDGVA`. 총 294 / 272 / 272 aa.
- ⑦ **DOI 논문 감 냉정 판정** — Phase 1 단독은 공개 감사 리포트/Zenodo DOI 수준이며, 동료심사 본논문은 아니다. Phase 2에서 **native vs composition-matched shuffle AF3 차이 + 3종 synteny + 재현성 감사**가 선명하게 나오면 "computational audit / structural plausibility" 단편 프리프린트로는 가치가 있지만, binding·기능 증명은 wet-lab 없이는 불가하다.

---

## 1. 난제 #170 원문 해부 — 무엇을 주장하는가

원문 제목: **"A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins"** (`[원문확인]`)

| # | 원문 주장 (요약) | 원문 수치·데이터 | 태그 |
| --- | --- | --- | --- |
| 1 | 세균 게놈 다수에 **jelly-roll 첫 β-strand를 잃은 "socket" 단백질**이 존재하고, 주로 Xanthomonadales·Acidobacteriota에 분포 | GTDB 199,214 genome(종 1개/genome) 중 **546 socket**, 그중 **478(87.5%)** 이 C-말단 `IFxDGFE`-like tag ≥3개; socket 없는 198,668개 중 250개(0.13%)만 ≥3개 → 약 **696배** `[계산: 원문 수치]` | `[원문확인]` |
| 2 | Tags는 **수출 단백질 C-말단**에 집중 | 9 clade 508 socket 게놈에서 stop codon 19잔기 이내 motif 21,187개 vs 같은 길이 직전 window 421개; 게놈당 median **36 tagged proteins**; 76%가 predicted export signal(전체 단백질 35%); tag-rich(≥8 tags) 40/40 genome에 socket, tag-poor(≤1) 5/710; phylogenetic contrast **17/20** | `[원문확인]` `[미확인]` |
| 3 | Socket과 tag는 **서로 보완적** | Whole domain 450개 중 **445개**에서 `IFxDGFE`-like motif **4–11잔기 뒤에 Trp**. Socket이 Trp을 가지면 short tag 우세(**12,769 vs 61**), socket이 Trp을 잃으면 long tag 우세(**6,887 vs 34**); whole domain 765개에서 공진화 coupling, 같은 게놈 pair가 shuffling보다 호환(z=3.5) | `[원문확인]` `[미확인]` |
| 4 | 구조 모델상 socket은 **TtX122B(PDB 8Q2A)의 첫 β-strand가 빠진 jelly-roll**이고, tag가 그 자리를 채운다 | Socket 4개 중 3개가 TtX122B 잔기 **39–50** 이후부터만 Foldseek 정렬; ESMFold2로 socket+tag co-fold: long tag **33/34**, short tag **14/17**에서 올바른 register; reversed/shuffled control은 **0/48**; 예시 A0A357KMR9 모델 TM-score **0.71**(207잔기 기준)·0.38(428잔기 기준); whole domain A0A7C5G353 vs 8Q2A TM **0.65** | `[원문확인]` `[미확인]` |
| 5 | **Anchor / sorting signal 가능성** | 536 socket 중 325 unanchored, 42 SLH, 169 dockerin; dockerin socket 중 135/169는 이웃 유전자가 cohesin; tag-rich Xanthomonadales 전부에 **exosortase H** 존재 | `[원문확인]` |
| 6 | **Potential follow-ups** | (i) tagged protein homolog가 whole jelly-roll을 가진 경우 771/3,744 vs untagged 79/7,200; (ii) dockerin socket–cohesin adaptor가 여러 단백질을 세포에 간접 고정할 수 있음 | `[원문확인]` |

**원문이 스스로 인정한 한계**: (a) socket과 tag의 공존은 **공통 조상(shared descent)** 때문일 수 있고 binding이 아닐 수 있다; (b) phylogenetic contrast 일부 반복에서 70% 기대에 못 미침; (c) ESMFold2에서 long tag는 다른 세균 속 tag도 33/33 붙고, 단일 잔기 변이도 대부분 붙음; (d) **binding은 실험적으로 전혀 시험되지 않음**; (e) tag는 C-말단 sorting signal일 수 있음. `[원문확인]`

---

## 2. 선행연구·경쟁 감사 전수조사 — **전담 감사 0팀**

> 조사 시각: 2026-12-27 12:00~12:18 KST. 로컬 스카우팅 스냅샷(11:39 KST) + 이번 API 재조회. `[API실측]`

| 소스 | 이번 조회 / 결과 | 판정 |
| --- | --- | --- |
| Claude Conjectures 사이트 | index revision `1797962665`: `#170` version 3, status `conjecture`, `status_changed_at: null`, `is_work_active` 없음 | **Open** `[원문확인]` |
| Zenodo | 11:39 KST 스카우팅 스냅샷에서 "Claude Conjectures" 36건 + "Claude Conjecture" 29건 전수 매핑 결과 **#170 전담 0건**. 이번 12시경 직접 API 재조회는 Cloudflare `403 Forbidden (unusual traffic)`로 차단됨 | **0건(스냅샷 기준)** `[선행검증]` |
| GitHub repositories | `Claude Conjecture 170` **0**, `socket jelly roll` **0**, `IFxDGFE` **0**, `jelly-roll socket` **0**. `conjecture-170` 4건은 모두 lean4human의 무관한 수학 문제 | **0건** `[API실측]` |
| GitHub 최신 메타 저장소 | `qedcheck/ai-scientist-audit-2026`은 c151·176·188·281·292·293·304·33 dossier만 있고 **#170 없음**; `LBD-Literature-Based-Discovery/conjecture-lab`은 270건 감사용 도구/마이크로태스크 네트워크로 **#170 전담 파일 없음** | **전담 0건** `[API실측]` |
| Europe PMC | `"Claude Conjecture" AND 170` 0; `"Claude Conjectures" AND socket` 0; `"IFxDGFE"` 0; `"naturally split jelly-roll"` 0; `socket AND jelly-roll AND bacteria` 7건은 모두 무관한 구조생물학 논문 | **0건** `[API실측]` |
| OpenAlex / Crossref | `naturally split jelly-roll`, `IFxDGFE`, `socket jelly-roll bacteria` 검색 → 관련 논문 0건(재즈 Jelly Roll Morton, 공학 socket 등만) | **0건** `[API실측]` |
| PostPrint | `site:postprint.net` 검색에서 Yanfeng Liu의 **270건 메타 claim–evidence 감사**만 걸림. #170 데이터 검증 아님 | **메타 1건, 전담 0건** `[API실측]` |
| 일반 웹 | Anthropic 논문·atomgrants 그랜트 페이지·뉴스만 확인. #170 전담 감사·프리프린트 없음 | **0건** `[API실측]` |

> ⚠️ **"0팀"의 정의**: 특정 가설의 데이터·구조·수치를 검증한 전담 팀. 270건 전체를 메타데이터·인용 수준으로 훑은 감사(Saluca, Liu, papipablito7, qedcheck 등)는 카운트에서 제외했지만, **공개 인덱스 밖 X/Bluesky 답글·비공개 슬랙·미공개 프리프린트는 잡지 못한다**. 이 한계는 남는다.

---

## 3. 공개 API 실측 검증

### 3.1 원문이 제시한 AlphaFold DB 후보 6개

원문 Data `dat5`의 6개 접근번호를 AlphaFold DB API / mmCIF와 UniProt REST로 대조했다. `[API실측]`

| Accession | UniProt 현재 상태 | AFDB organism | AFDB 길이 (mmCIF) | AFDB 평균 pLDDT | 비고 |
| --- | --- | --- | ---: | ---: | --- |
| **A0A7C5G353** | **Inactive (DELETED)** — Not part of a reference proteome | Chromatiales bacterium (taxid 2026725) | 496 | 68.6 | whole domain 예시; 201–496 구간 pLDDT 50–64로 낮음 |
| **D9PLQ0** | **Inactive (DELETED)** | sediment metagenome (749907) | 267 | 69.2 | whole domain; N-말단 1–50 구간 39.2 |
| **A0A0Q9L7W7** | **Inactive (DELETED)** | Arthrobacter sp. Soil736 (1736395) | 463 | 87.4 | whole domain |
| **A0A357KMR9** | **Inactive (DELETED)** | Gammaproteobacteria bacterium (1913989) | 428 | 85.3 | **원문의 "clearest socket" 모델** |
| **A0A1G6YD17** | Active (TrEMBL) | Aquimonas voraii (265719) | 281 | 82.5 | **socket 모델, Signal 1–22, Chain 23–281** |
| **A0A7W8FZL3** | Active (TrEMBL) | Chiayiivirga flava (659595) | 160 | 83.2 | cohesin-like partner 모델 |

- **중요**: 6개 중 4개가 UniProt에서 삭제 상태라 원문 링크를 그대로 열면 서열·주석을 바로 얻을 수 없다. AlphaFold DB `AF-<acc>-F1-model_v6.cif`에는 모델·서열이 남아 있어 이번 검증은 mmCIF에서 서열을 추출해 수행했다. 재현성을 위해 `raw/afdb/`에 mmCIF 6개를 보존했다. `[API실측]`
- mmCIF 길이는 AFDB API의 `uniprotStart/End`와 모두 일치(496, 267, 463, 428, 281, 160). `[API실측]`
- pLDDT는 Cα B-factor 기반 평균. 전체 잔기 기준이며 domain core만의 평균이 아니다. `[계산]`

### 3.2 `Ahniella affigens` 기준 오퍼론 — 원문 좌표 정확 재현

`GCF_003015185.1` / chromosome `NZ_CP027860.1` (5,971,549 bp complete; plasmid `NZ_CP027861.1` 149,386 bp). GFF/GenBank/RefSeq protein.faa 직접 대조. `[API실측]`

| 순서 | Locus tag | Protein ID | 좌표 (1-based) | Strand | 길이 | NCBI product | UniProt |
| ---: | --- | --- | --- | :---: | ---: | --- | --- |
| 1 | `C7S18_RS01940` | `WP_146151713.1` | 538,902–539,768 | + | 288 aa | dockerin type I domain-containing protein | (UniProt 대응 entry 미확인) |
| 2 | `C7S18_RS01945` | `WP_106889956.1` | 539,786–540,223 | + | 145 aa | hypothetical protein (DUF4189) | `A0A2P1PMH6` |
| 3 | `C7S18_RS01950` | `WP_106889957.1` | 540,241–542,286 | + | 681 aa | hypothetical protein (ASH domain-containing) | `A0A2P1PMG1` |

- 전체 span **538,902–542,286** = 원문 좌표와 정확히 일치. 3유전자 모두 + strand, intergenic gap 17 bp·17 bp로 **operon 형태**. `[API실측]`
- 1번 288 aa 단백질은 N-말단에 `...EMASACSVAAW...`로 **Cys–Trp**를 가지고, C-말단은 dockerin type I domain. 페이지 method의 "cysteine followed by tryptophan ahead of the core" socket 분류와 부합한다. `[계산]`
- 2번 145 aa는 DUF4189(Pfam PF13827) domain-containing protein(`A0A2P1PMH6`), signal 1–21. 3번 681 aa는 ASH-domain(`A0A2P1PMG1`) + C-말단 소수성 helix(추정, UniProt TM feature는 미주석). `[API실측]`
- **donor 후보 실측 예**: `WP_106889764.1` (`A0A2P1PLW5`, 679 aa, signal 1–21)은 C-말단이 `...LDDDNRIFIDGFE`로 **정확한 `IFIDGFE`**; `WP_106890183.1` (`A0A2P1PN23`, 1207 aa, signal 1–32)은 `...VFRDGFEAPPQPP` (13-aa short tag). 둘 다 같은 A. affigens 게놈. `[API실측]`

#### ⚠️ 원문 "87 tagged genes" 재현 결과

- A. affigens proteome `GCF_003015185.1_protein.faa` 4,590개 서열에서 C-말단 19잔기 이내 motif 검색:
  - strict 7-mer `[ILVMF]F.[DN]G[FY]E` → **51개** (51 unique; 32개가 stop 바로 앞 E에서 끝, 12개 +1, 1개 +3, 3개 +5, 1개 +6) `[계산]`
  - loose `F..G[FY][ED]` → **69개** `[계산]`
  - 원문 주장 **87개**와는 차이가 난다.
- 원문은 "motifs were scored with a **nine-position matrix** trained only on whole domains"라고만 하고 matrix를 공개하지 않았다. 따라서 87개를 정확히 재현할 수 없고, 21,187/421, 12,769/61, 6,887/34 같은 게놈 전체 통계도 재현 불가능하다. **원문 오류로 단정할 수는 없지만, 공개 데이터만으로 검증할 수 없는 재현성 공백**이다. `[원문확인]` `[미확인]`
- 같은 strict 7-mer 기준으로 `Aquimonas voraii` proteome 3,565개에서 60개, `Chiayiivirga flava` 3,281개에서 54개가 검출됐다. 세 게놈 모두 many-tag·socket 조합을 보인다. `[계산]`

### 3.3 ⭐ 3종 게놈 synteny — 새로운 관찰

A. affigens 기준 오퍼론의 주변 유전자를 `Aquimonas voraii` (GCF_900101825.1, scaffold)와 `Chiayiivirga flava` (GCF_014202825.1, scaffold)에서 찾아보니, 세 게놈 모두 **socket → small partner → large protein(표면단백질 후보)** 3유전자 오퍼론이 보존됐다. `[API실측]` `[계산]`

| 게놈 | Contig | 1) Socket (dockerin) | 2) Small partner | 3) Large surface protein | 전사 방향 |
| --- | --- | --- | --- | --- | --- |
| **Ahniella affigens** | `NZ_CP027860.1` | `WP_146151713.1` · 288 aa · 538,902–539,768 (+) | `WP_106889956.1` · 145 aa (DUF4189) · 539,786–540,223 (+) | `WP_106889957.1` · 681 aa (ASH + C-말단 소수성 helix 추정) · 540,241–542,286 (+) | + |
| **Aquimonas voraii** | `NZ_FNAG01000009.1` | `WP_143006680.1` = **A0A1G6YD17** · 281 aa · 76,900–77,745 (+) | `WP_091243787.1` · 139 aa · 77,765–78,184 (+) | `WP_143006681.1` · 434 aa · 78,224–79,528 (+) | + |
| **Chiayiivirga flava** | `NZ_JACHHP010000001.1` | `WP_183959838.1` · 257 aa · 1,009,101–1,009,874 (−) | `WP_183959837.1` = **A0A7W8FZL3** · 160 aa · 1,008,595–1,009,077 (−) | `WP_183959836.1` · 420 aa · 1,007,307–1,008,569 (−) | − |

- 세 게놈 모두 유전자 간격 17–39 bp로 매우 조밀하다. `[계산]`
- 서열 동일성(BLOSUM62 local alignment):
  - socket: A0A1G6YD17 ↔ A. affigens 288 aa **38.4%** (263 aa aligned); A0A1G6YD17 ↔ Chiayiivirga 257 aa **43.6%** (250 aa).
  - small partner: A0A7W8FZL3 ↔ Aquimonas 139 aa **32.1%** (137 aa); ↔ A. affigens 145 aa **21.1%** (133 aa); Aquimonas ↔ A. affigens **24.6%** (122 aa).
  - large protein: 39.0% (415 aa), 32.0% (409 aa), 42.2% (400 aa) across pairs. `[계산]`
- **의미**: 원문은 "dockerin socket 옆에 cohesin이 있는 경우 135/169"라고만 적었지만, 실제로는 **소형 partner + 대형 표면단백질까지 3유전자 cassette**가 보존된다. 이는 (i) socket–partner 결합 모델을 강화하고, (ii) 세 번째 표면단백질이 socket complex를 세포 표면에 표시(anchor)하는 역할일 수 있다는 새 가설을 준다. `[계산]` `[미확인]`
- 단, 3종만 본 것이며 536 socket 전체에서 보존된다는 증명은 아니다. small partner를 원문은 "cohesin-like"라 불렀지만 NCBI PGAP 주석은 A. affigens에서 **DUF4189**로만 표기한다 — canonical Pfam cohesin(PF00963) 주석은 없다. `[API실측]`

### 3.4 참조 PDB 구조 확인

| PDB | 원문에서의 역할 | 실측 메타데이터 |
| --- | --- | --- |
| **8Q2A** | TtX122B (Teredinibacter turnerae) 기준 구조 | "TtX122B — A domain of unknown function from T. turnerae protein TERTU_2913"; chain A 245 aa; 1 protein entity `Putative lipoprotein` |
| **3ZYP** | Cip1 (Hypocrea jecorina) | `Cellulose induced protein, Cip1`; 218 aa |
| **6SXT** | socket model best match (GH54) | `GH54 α-L-arabinofuranosidase soaked with aziridine inhibitor`; 483 aa |
| **2Y3N** | Type II cohesin–dockerin | `Type II cohesin-dockerin domain from Bacteroides cellulosolvens`; scaffoldin + GH48, 2 entities |

`[API실측]`

---

## 4. AF3 입력 3종 — 제출 가능 상태(미제출)

원칙: **원문이 명시한 socket + 같은 게놈 donor C-말단 tag**, 그리고 **조성 동일 셔플 대조**. 서열은 UniProt/AlphaFold DB/NCBI RefSeq에서 직접 추출·검증했다. `[API실측]` `[계산]`

### 4.1 선택한 socket과 donor

- **Socket**: `A0A1G6YD17` (Aquimonas voraii, `WP_143006680.1`, 281 aa; Signal **1–22**, Chain 23–281). 원문이 명시한 socket 모델 중 하나이고, 활성 UniProt·AFDB 구조 보유.
- **Donor tag (같은 게놈)**: `A0A1G6VLS4` (`WP_091241287.1`, 170 aa, Signal **1–23**, F5/8 type C domain protein)의 C-말단 13잔기 **`VFADGFEGDAAVP`** (158–170번).
  - motif `VFADGFE`는 Aquimonas strict 7-mer hits 60개 중 **9회로 가장 흔한 변이형** — 한 가지 특이 변이만 고른 cherry-pick을 줄이기 위함. `[계산]`
- **조성 동일 셔플**: `GAVDFAPFEDGVA` — 원 tag와 정확히 같은 조성(V2 F2 A3 D2 G2 E1 P1, 13 aa), motif 없음(`[ILVMF]F.[DN]G[FY]E` 0), `F..G[FY][ED]` 0, 단순 역순 아님. `[계산]`

### 4.2 파일 목록

| 파일 | 체인 A | 체인 B | 총 잔기 | 목적 | Seed |
| --- | --- | --- | ---: | --- | --- |
| `inputs/af3_170_A0A1G6YD17_full_native.json` | full 1–281 (281 aa) | `VFADGFEGDAAVP` (13) | 294 | 신호펩타이드 포함 민감도 | 17001 |
| `inputs/af3_170_A0A1G6YD17_mature_native.json` | mature 23–281 (259 aa) | `VFADGFEGDAAVP` (13) | 272 | **1순위 본 실험** | 17002 |
| `inputs/af3_170_A0A1G6YD17_mature_shuffled.json` | mature 23–281 (259 aa) | `GAVDFAPFEDGVA` (13) | 272 | **조성 동일 셔플 대조** | 17003 |

- 스키마: `dialect: "alphafoldserver"`, `version: 3`, 파일당 1 job, `proteinChain` 2개 (`count: 1`, `useStructureTemplate: true`). AlphaFold Server 한도 이내. 리간드·이온 없음. `[계산]`
- 서열 검증: `inputs/README_inputs.md`, `data/socket170_metadata.json`, `results/verification_summary.json`.

### 4.3 결과 해석 시 사전 기준(제안)

AF3 결과 ZIP을 받으면 아래를 먼저 기록하는 것이 좋다:
1. 두 체인 pLDDT, 체인 간 PAE, peptide가 socket의 missing-strand 자리(마지막 β-strand 옆)에 있는지.
2. motif `VFADGFE`의 register — β-strand H-bond 및 backbone 거리.
3. **mature native vs mature shuffled**의 차이(peptide pLDDT, interface PAE, gap occupancy).
4. full native가 mature native와 같은 자리를 쓰는지(신호펩타이드가 gap을 방해하는지).

> ⚠️ positive AF3 결과만으로 binding을 주장하면 안 된다. 원문 ESMFold2에서도 reversed/shuffled tag가 gap에 "도달은 했지만 confidence가 없었다"고 보고했다. negative 결과도 AF3·ESMFold의 한계일 수 있어 **"binding이 아니다"라고 단정하지 않는다**.

---

## 5. 자기반증·한계

1. **UniProt 후보 4/6 삭제** — 원문 링크의 `A0A7C5G353`, `D9PLQ0`, `A0A0Q9L7W7`, `A0A357KMR9`는 현재 UniProt에서 `DELETED`. AlphaFold DB 모델은 남아 있지만, UniProt page를 통한 서열·주석 재현은 안 된다. 우리는 mmCIF 서열을 보존했지만, 다른 감사자가 같은 문제를 겪을 수 있다. `[API실측]`
2. **"87 tagged genes" 미재현** — strict 51 / loose 69. 9-position matrix 미공개로 수치 재현 불가. genome-wide 통계(199,214; 546; 478; 250; 21,187; 421; 17/20; 33/34; 14/17; 0/48)도 **이번 Phase 1에서 직접 재계산하지 않았다**. `[미확인]`
3. **C-말단 sorting signal 대안** — 세 게놈 모두 **exosortase H** annotation을 가진다(A. affigens `WP_106891407.1`; Aquimonas `WP_091243216.1`; Chiayiivirga `WP_183959785.1`). 원문도 이 대안을 명시했다. 다만 canonical exosortase H target architecture(IPTLxxWG motif + TM helix + basic cluster)는 7–13-aa C-말단 tag가 stop codon 바로 앞/근처에서 끝나는 우리 tag 세트에는 맞지 않는다. 그래도 **정렬 신호일 가능성은 실험 전까지 배제 불가**. `[API실측]` `[원문확인]`
4. **공통 조상(shared descent) 교란** — socket과 tag의 공존·상보성은 계통 때문일 수 있다. 3종 synteny 보존은 binding 증명이 아니라 **계통 보존**의 증거일 수도 있다. `[원문확인]`
5. **Synteny는 3종만** — A. affigens·Aquimonas·Chiayiivirga 3종에서 3-gene cassette를 봤을 뿐, 536 socket 전체 보존율은 계산하지 않았다. large protein이 정말 surface anchor인지도 미검증. `[계산]` `[미확인]`
6. **partner 명명** — 원문 "cohesin-like partner"와 달리 A. affigens 145-aa 단백질은 Pfam DUF4189 (`A0A2P1PMH6`)다. canonical cohesin(PF00963)이 아니다. "cohesin-like"은 구조/위치 기반 추정일 수 있다. `[API실측]`
7. **Donor tag 선택 편향** — Aquimonas에서 가장 흔한 motif `VFADGFE`를 골랐지만 donor 1개, tag 13-aa short tag 1개만 테스트한다. 60개 tag 전체 대표성은 없다. Phase 2에서 5–10개 tag(short/long 포함)로 확장 필요. `[계산]`
8. **AF3의 한계** — AF3 공동접힘은 용액 결합·친화도·in vivo 기능을 보여주지 않는다. tag가 first strand와 서열 유사하기 때문에 generic strand complementation이 일어날 수 있고, shuffled control도 어느 정도 gap에 들어갈 수 있다. **negative가 곧 반증은 아니다.**
9. **원문 구조 수치 미재현** — Foldseek E-value, TM-score 0.71/0.38/0.65, ESMFold2 33/34·14/17·0/48은 이번에 직접 계산하지 않았다. `[원문확인]` `[미확인]`

---

## 6. DOI 논문 감 냉정 판정

| 형태 | 판정 | 이유 |
| --- | --- | --- |
| **동료심사 본논문** (IF 있는 저널) | **아직 무리** | wet-lab binding/affinity 없음. 원문 Anthropic 자체가 genome-wide 199,214 genome + ESMFold2 34 pair + 구조 비교를 이미 제시. 우리 Phase 1은 재검증·synteny 확장·재현성 감사 수준. |
| **공개 프리프린트 / Zenodo DOI (감사 리포트)** | **Phase 2 결과에 따라 가능** | 조건: (a) AF3 native vs composition-matched shuffle에서 선명한 차이, (b) 3종 synteny + partner/third gene 보존, (c) UniProt 4/6 deleted·87 tags 미재현 같은 재현성 감사. "실험적 발견"이 아니라 **"computational structural audit + testable roadmap"**으로 한정하면 가치가 있다. |
| **Phase 1 단독 DOI** | **약함** | 지금은 "0팀 빈자리 + 입력 준비 + synteny 관찰" 단계. AF3 결과가 없으면 독립 프리프린트로는 짧고, #292 3부작 같은 체급은 아니다. |

**#292와 비교**: #292는 holo 복합체·포켓 밀폐·할라이드 선택성·3부작까지 갔지만, #170은 지금 **원문 가설이 1편의 관측 논문 수준으로 이미 방대**하고 우리는 그 위에 구조 검증을 얹는 단계다. Phase 2가 "AF3가 native tag를 gap에 고신뢰로 넣고 shuffle은 못 넣는다"를 보여주면, 그때 **#281 감사 리포트보다 한 체급 위의 구조 감사 노트**가 될 수 있다. 반대로 AF3가 애매하면 "negative/limitations note"로서만 가치가 낮아진다.

---

## 7. 다음 단계 (Phase 2 제안)

1. **AF3 제출(우선순위)**: `mature_native` → `mature_shuffled` → `full_native`. 결과 ZIP을 받으면 `research/socket-170/af3/<job_name>/`에 풀어 분석.
2. **구조 분석**: AlphaFold DB `AF-A0A1G6YD17-F1-model_v6.cif`와 정렬해 tag가 빠진 첫 β-strand 자리(마지막 strand 옆)에 들어가는지; peptide pLDDT, PAE, interface H-bond, register 정량.
3. **Tag 확장**: Aquimonas 60 strict tag 중 5–10개(대표 motif·short/long·tag length 다양) + A. affigens donor 2개(`IFIDGFE`, `VFRDGFEAPPQPP`) + composition-matched shuffle controls. 가능하면 A. affigens socket `WP_146151713.1`과 A0A357KMR9 socket도 별도 테스트.
4. **9-position matrix 재구성 시도**: 원문이 공개하지 않았으므로, 공개 whole-domain 450개(또는 AFDB whole domains)에서 자체 PWM을 만들어 87 tag 수치가 재현되는지 검증. 안 되면 "matrix 비공개" 한계를 명시.
5. **Synteny 확장**: 536 socket 후보 전체(또는 GTDB Xanthomonadales·Acidobacteriota 표본)에서 socket→partner→third gene 보존율 계산. large protein이 anchor인지 도메인 architecture(TM, SLH, dockerin) 조사.
6. **실험 전 검증**: exosortase H sorting signal 대안, shared descent 교란을 문헌·계통으로 정리. wet-lab(정제 socket+tag binding, ITC/SPR, pull-down)은 별도 협업 없이는 불가.

---

## 8. 산출물 파일

| 경로 | 내용 |
| --- | --- |
| `research/socket-170/phase1-audit-2026-12-27.md` | 이 보고서 |
| `research/socket-170/inputs/af3_170_A0A1G6YD17_full_native.json` | AF3 full socket (281) + native tag (13) |
| `research/socket-170/inputs/af3_170_A0A1G6YD17_mature_native.json` | AF3 mature socket (259) + native tag (13) |
| `research/socket-170/inputs/af3_170_A0A1G6YD17_mature_shuffled.json` | AF3 mature socket (259) + composition-matched shuffle (13) |
| `research/socket-170/inputs/README_inputs.md` | AF3 제출·해석 안내 |
| `research/socket-170/data/socket170_sequences_verified.fasta` | 검증 서열 16종 (socket·partner·third·donor·tag) |
| `research/socket-170/data/socket170_metadata.json` | 길이·SHA-256·좌표·tag 출처 |
| `research/socket-170/results/verification_summary.json` | 입력 검증·오퍼론·synteny·tag count·UniProt status 요약 |
| `research/socket-170/results/afdb_plddt_summary.json` | AFDB 6개 후보 pLDDT 요약 |
| `research/socket-170/raw/` | 원문 page JSON, AFDB mmCIF 6개, NCBI proteome/GFF, UniProt JSON, PDB 메타 등 원자료 |
| `research/socket-170/scripts/make_inputs.py` | FASTA·AF3 JSON·metadata 재생성 |
| `research/socket-170/scripts/verify_socket170.py` | 검증 스크립트 |

---

*업데이트: 2026-12-27 12:21 KST · 길보다 1인 연구실 Phase 1 감사 (로컬 전용, 외부 제출 없음)*
