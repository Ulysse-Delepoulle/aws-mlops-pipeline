import os
from src.train import train
from src.config import MODEL_PATH


def test_train_returns_float():
    accuracy = train()
    assert isinstance(accuracy, float)


def test_accuracy_in_valid_range():
    accuracy = train()
    assert 0.0 <= accuracy <= 1.0


def test_model_file_created():
    train()
    assert os.path.exists(MODEL_PATH)
