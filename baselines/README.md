# Baselines

본인 모델 + 비교 모델들이 여기 살아요. 각 baseline은 `trainer.py` wrapper를 통해 통일된 인터페이스로 호출됨.

## 추가 방법

### 본인 모델
1. `your_method/` 폴더를 본인 모델 이름으로 rename
2. `trainer.py`에 학습 로직 구현 (Trainer 클래스)
3. `__init__.py` 정리
4. `run_<task>.py`에서 import

### 외부 baseline (논문 코드)
1. `setup_baselines.sh`에 clone 명령 추가
2. `<baseline_name>/trainer.py` wrapper 작성 (원본 코드를 그대로 두고 wrapper만 추가)
3. 임포트 충돌 발생 시 `_import_helper.py` 사용

## 통일 인터페이스 (Trainer)

```python
class Trainer:
    def __init__(self, input_dims, device='cuda', **kwargs):
        ...

    def fit(self, train_data, **kwargs):
        """Train the model on train_data."""
        ...

    def evaluate(self, test_data, **kwargs):
        """Return dict of metrics."""
        ...

    def save(self, path):
        ...

    @classmethod
    def load(cls, path):
        ...
```

## 임포트 충돌

여러 baseline이 같은 모듈명을 가질 때 (예: `models`, `utils`) `_import_helper.py`에서 `sys.modules` swap으로 격리.
