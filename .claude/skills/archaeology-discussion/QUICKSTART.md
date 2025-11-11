# ⚡ 발굴조사보고서 고찰 자동 작성 - Quick Start

**5분 안에 시작하기**

## 🎯 목표

"고찰 작성해줘" 한 번의 명령으로 문화재청 표준양식 고찰을 자동 생성합니다.

## ⏱️ 소요 시간

- **최소 구성**: 5분
- **권장 구성**: 30분

---

## Step 1: 폴더 생성 (1분)

```bash
# 프로젝트 디렉터리로 이동
cd your_project/

# 3개 폴더 생성
mkdir -p 1_main_report 2_papers 3_comparison_sites
```

---

## Step 2: 파일 복사 (3분)

### 필수: 폴더1 (완료된 발굴조사보고서)

```bash
# 완료된 보고서 PDF를 복사
cp ~/Documents/OO유적_발굴조사보고서.pdf 1_main_report/
```

**이것만으로도 실행 가능!**

### 선택: 표 데이터 (추가 정확도)

```bash
# CSV 표 파일이 있다면
mkdir -p 1_main_report/tables
cp ~/Documents/features.csv 1_main_report/tables/
cp ~/Documents/artifacts.csv 1_main_report/tables/
cp ~/Documents/dating.csv 1_main_report/tables/
```

### 선택: 폴더2 (논문)

```bash
# 관련 논문 PDF 복사
cp ~/Papers/김철수_2020_*.pdf 2_papers/
cp ~/Papers/이영희_2018_*.pdf 2_papers/
```

### 선택: 폴더3 (주변 유적 보고서)

```bash
# 비교 유적 보고서 복사
cp ~/Reports/가평_대성리유적.pdf 3_comparison_sites/
cp ~/Reports/양평_양수리유적.pdf 3_comparison_sites/
```

---

## Step 3: 확인 (30초)

```bash
# 폴더 구조 확인
tree -L 2

# 또는
ls -la 1_main_report/
ls -la 2_papers/
ls -la 3_comparison_sites/
```

**기대 결과:**
```
your_project/
├── 1_main_report/
│   └── OO유적_보고서.pdf  ✓ (최소 1개 필요)
├── 2_papers/
│   ├── paper1.pdf  (선택)
│   └── paper2.pdf
└── 3_comparison_sites/
    ├── site_A.pdf  (선택)
    └── site_B.pdf
```

---

## Step 4: 실행! (30초)

Claude Code를 열고 입력:

```
고찰 작성해줘
```

**끝!**

---

## 📊 실행 과정 (자동)

```
[Phase 1] 자료 수집 중...
✓ 1_main_report/ 스캔 완료
✓ 층서·유구·유물 데이터 추출
✓ 2_papers/ 논문 분석 (있는 경우)
✓ 3_comparison_sites/ 비교 유적 분석 (있는 경우)

[Phase 2] 고찰 생성 중...
✓ ① 조사경위 및 연구사
✓ ② 층서 및 퇴적환경
✓ ③ 유구 현황 및 해석
✓ ④ 유물 조합 및 형식 분류
✓ ⑤ 연대 및 편년
✓ ⑥ 공간구조 및 생활상
✓ ⑦ 주변 유적과의 비교
✓ ⑧ 문화사적 의의
✓ ⑨ 맺음말

[Phase 3] 검증 및 출력...
✓ 인용 검증 완료
✓ 총 10,500자 생성

✅ 완료! discussion_final.md 생성
```

---

## 🎓 구성별 비교

| 구성 | 소요시간 | 파일 | 고찰 품질 | 권장 |
|------|---------|------|----------|------|
| 최소 | 5분 | 폴더1 보고서 1개 | ⭐⭐⭐ | 빠른 초안 |
| 기본 | 15분 | 폴더1 보고서 + CSV 표 | ⭐⭐⭐⭐ | 일반 사용 |
| 권장 | 30분 | 폴더1+2+3 전부 | ⭐⭐⭐⭐⭐ | 최고 품질 |

---

## 💡 팁

### 폴더1 (필수)

**반드시 포함:**
- ✅ 완료된 발굴조사보고서 PDF (1개 이상)

**있으면 좋음:**
- 📊 tables/features.csv (유구 목록)
- 📊 tables/artifacts.csv (유물 집계)
- 📊 tables/dating.csv (연대 결과)

### 폴더2 (선택)

**권장 논문 3-5편:**
- 해당 지역 선행연구
- 해당 시대 유구·유물 연구
- 편년 연구

**파일명 팁:**
```
저자_연도_제목.pdf
예: 김철수_2020_한강유역청동기시대취락연구.pdf
```

### 폴더3 (선택)

**권장 비교 유적 3-5곳:**
- 반경 10-20km 이내
- 동일 시대
- 동일 유적 유형

**파일명 팁:**
```
지역_유적명.pdf
예: 가평_대성리유적_발굴조사보고서.pdf
```

---

## ❓ FAQ

### Q: 폴더2와 3이 없으면 어떻게 되나요?

**A:** 폴더1만 있어도 실행됩니다!
- 폴더2 없음 → 논문 인용 없이 고찰 생성
- 폴더3 없음 → 주변 유적 비교 없이 생성

최소한 **폴더1 + 보고서 PDF 1개**만 있으면 OK!

### Q: 보고서가 여러 권(본문편, 도면편, 사진편)이에요

**A:** 모두 폴더1에 넣으세요!

```
1_main_report/
├── OO유적_본문편.pdf
├── OO유적_도면편.pdf
└── OO유적_사진편.pdf
```

자동으로 모든 PDF를 읽습니다.

### Q: 고찰 분량을 조절하고 싶어요

**A:** 명령에 추가 요청:

```
고찰 작성해줘. 전체 15,000자 이상으로 상세하게 작성해줘.
```

또는

```
고찰 작성해줘. 5,000자 이내로 간결하게 작성해줘.
```

### Q: 특정 섹션만 작성하고 싶어요

**A:** 섹션 지정:

```
"⑦ 주변 유적과의 비교" 섹션만 작성해줘.
```

### Q: PDF가 이미지 스캔본이에요 (텍스트 추출 불가)

**A:** OCR 처리 후 다시 PDF로 저장하세요:
- Adobe Acrobat: 도구 → 텍스트 인식
- 온라인: https://www.ilovepdf.com/ocr-pdf

---

## 🚨 트러블슈팅

### "폴더를 찾을 수 없습니다" 오류

```bash
# 현재 위치 확인
pwd

# 프로젝트 루트로 이동
cd /path/to/your/project

# 폴더 다시 생성
mkdir -p 1_main_report 2_papers 3_comparison_sites
```

### "PDF 읽기 실패" 오류

```bash
# PDF가 텍스트 추출 가능한지 테스트
pdftotext 1_main_report/report.pdf test.txt
cat test.txt

# 내용이 보이면 OK
# 내용이 없으면 → OCR 필요
```

### "데이터가 너무 적어서 고찰 작성 불가"

**최소 요구사항 확인:**
- ✅ 폴더1 존재
- ✅ PDF 파일 1개 이상
- ✅ PDF가 텍스트 추출 가능

보고서가 너무 짧거나 데이터가 부족하면 경고가 표시됩니다.

---

## 📚 더 알아보기

### 상세 문서
- **README.md**: 전체 기능 설명
- **SKILL.md**: 자동 파이프라인 상세 설명
- **templates/folder_structure_guide.md**: 폴더 준비 완벽 가이드

### 예시 파일
- **examples/example_discussion.md**: 완성된 고찰 예시 (6,500자)
- **templates/terminology_glossary.md**: 고고학 표준 용어 700+개

---

## ✅ 체크리스트

### 실행 전
- [ ] 프로젝트 루트에 3개 폴더 생성
- [ ] 1_main_report/ 안에 보고서 PDF 1개 이상
- [ ] (선택) 2_papers/ 안에 논문 PDF
- [ ] (선택) 3_comparison_sites/ 안에 비교 유적 보고서

### 실행 후
- [ ] discussion_final.md 파일 생성 확인
- [ ] 전체 8,000-12,000자 범위 확인
- [ ] 9개 섹션 모두 포함 확인
- [ ] 표/도 인용 정상 확인
- [ ] **전문가 검토 필수** ⚠️

---

## 🎉 성공!

이제 "고찰 작성해줘" 한 번의 명령으로
문화재청 표준양식 고찰을 자동 생성할 수 있습니다!

**중요:** AI 생성 고찰은 초안입니다.
반드시 책임 조사자의 검토와 수정을 거쳐야 합니다.

---

**다음 단계:**
1. 생성된 `discussion_final.md` 열기
2. 내용 검토 및 수정
3. 보고서 본문에 삽입
4. 전문가 최종 검수

**문의:** 상세 가이드는 README.md 참조
