from pathlib import Path

from sentence_transformers import SentenceTransformer

from app_paths import MODEL_DIR


if __name__ == "__main__":
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2", device="cpu")
    model.save(str(MODEL_DIR))
    print(f"Model saved to {MODEL_DIR.relative_to(Path(__file__).resolve().parent)}")
