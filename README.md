# Research Project Template

새 시계열 ML/연구 프로젝트 시작용 베이스 템플릿. `CF-JEPA` 구조 기반.

## 🎯 사용법

```bash
# 1. 템플릿 복사 (gitignore된 _archive 빼고)
cp -r research-template/ <your-new-project>/
cd <your-new-project>/

# 2. 본인 모델 이름으로 rename
mv baselines/your_method baselines/<your_model>

# 3. config + requirements 수정
vi config.py
vi requirements.txt

# 4. git init + first commit
git init
git add .
git commit -m "init: from research-template"
```

## 📁 구조

```
<your-project>/
├── README.md, CLAUDE.md, LICENSE
├── config.py                    # 데이터 경로 / 글로벌 설정
├── requirements.txt
├── .gitignore
│
├── baselines/                   # 비교 모델 모음
│   ├── _import_helper.py       # 임포트 충돌 방지
│   ├── README.md               # baseline 추가 가이드
│   └── <your_model>/           # 본인 모델
│       ├── __init__.py
│       ├── trainer.py          # 학습 wrapper
│       └── README.md
│
├── data/                        # 원본 데이터 (gitignore)
├── splits/                      # 데이터셋 split 정의 (tracked)
│
├── scripts/
│   ├── benchmarks/             # 논문 main 진입점
│   └── studies/                # 보조 분석 (efficiency, ablation 등)
│
├── analysis/                    # 결과 분석 (CSV, paper용 표)
│   ├── ablation/
│   ├── results/                # 최종 결과 표
│   └── _archive/               # 옛 분석
│
├── results/                     # 실험 출력 (gitignore)
├── tools/, utils/               # 유틸
│
├── manuscript/                  # 논문 작업
│   ├── README.md               # 원고 폴더 정리 규칙 (제출 · 리비전 · 보관)
│   ├── drafts/                 # 지금 원고 글 (최신본만)
│   ├── figures/                # 지금 그림 (최신본만)
│   ├── version/                # 만든 Word · PDF 와 만드는 도구
│   ├── notes/                  # 지금 쓰는 메모
│   ├── references/             # 참고문헌
│   ├── submission/             # 저널 · 라운드별로 낸 것
│   └── _archive/               # 옛것
│
├── setup_baselines.sh           # baseline 자동 설치
└── run_classification.{py,sh}   # 진입점 예시 (cls/fcst/ano 등)
```

## 🧠 핵심 원칙

1. **`run_<task>.py` + `run_<task>.sh` 짝**: 모든 진입점은 Python + shell wrapper 짝.
2. **`baselines/<method>/` 패턴**: 본인 모델도 baseline 중 하나로 — 공정 비교 framework 자연스럽게 구축.
3. **gitignore 영역**:
   - `data/` (원본)
   - `results/` (실험 출력)
   - `*.csv` (analysis/ 안의 것은 tracked, results/ 안은 ignored)
4. **tracked 영역**:
   - `splits/` (재현성을 위해)
   - `analysis/*.csv` (paper 결과 표는 항상 tracked)
   - `manuscript/` (비공개 저장소일 때만; 공개 저장소면 `.gitignore` 에 넣기)
5. **`config.py`로 경로 중앙화**: 코드에 절대경로 박지 말 것.

## 📊 분석 결과 정리 규칙

- `analysis/<task>/` — task별 결과 CSV (cls, fcst, ano 등)
- `analysis/ablation/` — ablation 표
- `analysis/results/<paper-table-name>.csv` — 논문에 들어갈 final 표
- `analysis/_archive/` — 옛 실험 / 폐기된 분석

## 📝 적용 권장 프로젝트

- 신규 시계열 ML 연구 (representation, forecasting, anomaly detection)
- baseline 비교가 핵심인 연구
- 논문 워크플로 (drafts → figures → references → submission)

## 📜 라이선스

MIT. 본인 fork 후 자유롭게 사용.
