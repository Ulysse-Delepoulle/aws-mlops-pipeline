import json
import os
import numpy as np
import pytest
from src.train import train
from src.inference import model_fn, input_fn, predict_fn, output_fn
from src.config import MODEL_PATH


@pytest.fixture(scope="module")
def model():
    train()
    return model_fn(os.path.dirname(MODEL_PATH))


def test_model_loads(model):
    assert model is not None


def test_predict_valid_class(model):
    sample = np.array([[5.1, 3.5, 1.4, 0.2]])
    prediction = predict_fn(sample, model)
    assert prediction[0] in [0, 1, 2]


def test_input_fn_parses_json():
    body = json.dumps({"inputs": [[5.1, 3.5, 1.4, 0.2]]})
    result = input_fn(body)
    assert result.shape == (1, 4)


def test_output_fn_returns_json(model):
    sample = np.array([[5.1, 3.5, 1.4, 0.2]])
    prediction = predict_fn(sample, model)
    output = output_fn(prediction)
    parsed = json.loads(output)
    assert "predictions" in parsed
    assert len(parsed["predictions"]) == 1
