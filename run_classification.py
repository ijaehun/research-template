"""Classification benchmark entry point.

Usage:
    python run_classification.py --method your_method --dataset UCR --seed 42

Pair this with run_classification.sh for batch runs.
"""
import argparse
from pathlib import Path

from config import RESULTS_ROOT, SPLITS_DIR


def get_trainer(method, input_dims, device="cuda", **kwargs):
    """Dispatch to the right baseline's Trainer."""
    if method == "your_method":
        from baselines.your_method import Trainer
        return Trainer(input_dims=input_dims, device=device, **kwargs)
    # elif method == "baseline_a":
    #     from baselines.baseline_a import Trainer
    #     return Trainer(...)
    else:
        raise ValueError(f"Unknown method: {method}")


def load_dataset(name):
    """TODO: implement dataset loading (UCR / UEA / etc.)."""
    raise NotImplementedError


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--method", required=True)
    parser.add_argument("--dataset", required=True)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--n_epochs", type=int, default=200)
    parser.add_argument("--batch_size", type=int, default=16)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--out_dir", default=str(RESULTS_ROOT / "cls"))
    args = parser.parse_args()

    # Load data
    train_data, test_data, input_dims = load_dataset(args.dataset)

    # Train
    trainer = get_trainer(args.method, input_dims, device=args.device,
                          n_epochs=args.n_epochs, batch_size=args.batch_size)
    trainer.fit(train_data)

    # Evaluate
    metrics = trainer.evaluate(test_data)

    # Save row to results CSV
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_csv = out_dir / f"{args.method}_{args.dataset}_seed{args.seed}.csv"
    # TODO: write CSV row

    print(f"✅ {args.method} / {args.dataset} / seed={args.seed} → {metrics}")


if __name__ == "__main__":
    main()
