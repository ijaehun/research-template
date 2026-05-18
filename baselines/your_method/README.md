# <your_method>

(Replace this README with your model's description.)

## Method

- Paper:
- Key idea:
- Architecture:

## Usage

```python
from baselines.your_method import Trainer

trainer = Trainer(input_dims=X.shape[-1], device="cuda")
trainer.fit(train_data)
metrics = trainer.evaluate(test_data)
```

## Hyperparameters

| Param | Default | Notes |
|---|---|---|
| `n_epochs` | 200 | Fixed per harness convention |
| `batch_size` | 16 | Fixed |
| (add your own) | | |
