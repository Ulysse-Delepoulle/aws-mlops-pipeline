import sys
import joblib
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from src.config import MODEL_PATH, ACCURACY_THRESHOLD


def validate():
    iris = load_iris()
    X, y = iris.data, iris.target
    _, X_test, _, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = joblib.load(MODEL_PATH)
    accuracy = accuracy_score(y_test, model.predict(X_test))

    print(f"Accuracy: {accuracy:.4f} | Threshold: {ACCURACY_THRESHOLD}")

    if accuracy < ACCURACY_THRESHOLD:
        print("FAILED: Model did not meet accuracy threshold.")
        sys.exit(1)

    print("PASSED: Model meets accuracy threshold.")
    return accuracy


if __name__ == "__main__":
    validate()
