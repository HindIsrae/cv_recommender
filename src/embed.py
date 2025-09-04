from sentence_transformers import SentenceTransformer
import numpy as np

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"  # tiny & fast; swap for better

_model = SentenceTransformer(MODEL_NAME)
_device ="cpu"
_model.to(_device)

def embed(texts, batch_size=32):
    """Return 2-D numpy array [N, dim]."""
    return _model.encode(
        texts, batch_size=batch_size, convert_to_numpy=True, show_progress_bar=True
    )
