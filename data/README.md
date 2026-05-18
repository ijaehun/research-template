# Data

원본 데이터셋이 여기 들어갑니다. **이 폴더 내용은 git에 안 올라가요** (`.gitignore`로 제외).

## 권장 구조

```
data/
├── UCR/        # UCR Time Series Classification Archive (128 datasets)
├── UEA/        # UEA Multivariate TSC Archive (30 datasets)
├── forecast/   # ETTh1.csv, ETTm1.csv, electricity.csv, weather.csv, etc.
├── anomaly/    # KPI, Yahoo, etc.
└── _raw/       # 전처리 전 원본
```

## 받는 곳

- **UCR**: https://www.timeseriesclassification.com/
- **UEA**: 같은 사이트
- **ETT**: https://github.com/zhouhaoyi/ETDataset
- **기타 forecasting**: 각 논문 repo 참조

## 다른 머신에서 사용

`config.py`의 `DATA_ROOT`를 환경변수로 오버라이드:
```bash
export DATA_ROOT=/path/to/shared/data
```
