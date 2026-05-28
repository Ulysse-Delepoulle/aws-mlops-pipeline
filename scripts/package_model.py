import os
import tarfile
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.config import MODEL_PATH

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INFERENCE_SCRIPT = os.path.join(BASE_DIR, "src", "inference.py")
OUTPUT_ARCHIVE = os.path.join(BASE_DIR, "model.tar.gz")
STAGING_DIR = os.path.join(BASE_DIR, "build_staging")


def package():
    if not os.path.exists(MODEL_PATH):
        print(f"ERROR: model not found at {MODEL_PATH}. Run src/train.py first.")
        sys.exit(1)

    os.makedirs(STAGING_DIR, exist_ok=True)
    code_dir = os.path.join(STAGING_DIR, "code")
    os.makedirs(code_dir, exist_ok=True)
    shutil.copy(MODEL_PATH, os.path.join(STAGING_DIR, "model.joblib"))
    shutil.copy(INFERENCE_SCRIPT, os.path.join(code_dir, "inference.py"))

    with tarfile.open(OUTPUT_ARCHIVE, "w:gz") as tar:
        tar.add(os.path.join(STAGING_DIR, "model.joblib"), arcname="model.joblib")
        tar.add(os.path.join(code_dir, "inference.py"), arcname="code/inference.py")

    shutil.rmtree(STAGING_DIR)
    print(f"Packaged: {OUTPUT_ARCHIVE}")


if __name__ == "__main__":
    package()
