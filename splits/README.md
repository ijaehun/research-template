# Splits

데이터셋 선택 (subset) 정의 파일. 재현성을 위해 **git에 tracked**.

## 형식

각 파일은 줄 단위 데이터셋 이름:

```
# tier 1 — fast verification (~30 datasets)
ACSF1
Adiac
ArrowHead
...
```

- `#` 으로 시작하는 줄: 코멘트
- 빈 줄: 무시
- 파일 이름 규약: `datasets_<archive>_<tier>.txt` (예: `datasets_ucr_t1.txt`)

## Tier 권장

- **t1**: 빠른 검증용 (~30개, 10분 내 끝)
- **t2**: 중간 (~60개)
- **t3**: 전체 (UCR 128개, UEA 30개)

`run_<task>.sh` 의 `SPLIT_FILE` 변수로 사용.
