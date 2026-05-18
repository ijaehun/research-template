"""Trainer wrapper for <your_method>.

Replace this with your actual training logic. The Trainer interface is
the contract that `run_<task>.py` calls — keep .fit() and .evaluate()
stable across baselines for fair comparison.
"""
import torch
import torch.nn as nn


class Model(nn.Module):
    """Define your model architecture here."""

    def __init__(self, input_dims, **kwargs):
        super().__init__()
        # TODO: build your model
        self.encoder = nn.Identity()

    def forward(self, x):
        return self.encoder(x)


class Trainer:
    def __init__(self, input_dims, device="cuda", local_rank=-1, **kwargs):
        self.device = device
        self.model = Model(input_dims, **kwargs).to(device)
        # TODO: optimizer / scheduler / loss

    def fit(self, train_data, n_epochs=200, **kwargs):
        """Train on train_data. Return self for chaining."""
        # TODO: implement training loop
        return self

    def evaluate(self, test_data, **kwargs):
        """Return dict of metric names -> values."""
        # TODO: implement evaluation
        return {}

    def encode(self, data, **kwargs):
        """Return learned representations (for SSL/contrastive methods)."""
        # TODO: implement
        return None

    def save(self, path):
        torch.save(self.model.state_dict(), path)

    @classmethod
    def load(cls, path, input_dims, device="cuda", **kwargs):
        trainer = cls(input_dims, device=device, **kwargs)
        trainer.model.load_state_dict(torch.load(path, map_location=device))
        return trainer
