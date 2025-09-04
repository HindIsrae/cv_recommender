# src/config.py
"""
Configuration centrale du projet CV↔Job Matcher
Modifiez UNIQUEMENT les constantes ci-dessous selon votre environnement.
"""

from pathlib import Path
import os

# ─────────────────────────────────────────────────────────────
# Dossiers racine
# (adaptés automatiquement si la variable d’environnement BASE_DIR est définie)
# ─────────────────────────────────────────────────────────────
BASE_DIR   = Path(os.getenv("BASE_DIR", Path(__file__).resolve().parents[2]))

DATA_DIR   = BASE_DIR / "data"
CV_DIR     = DATA_DIR / "cvs"
JOB_DIR    = DATA_DIR / "jobs"

INDEX_DIR  = BASE_DIR / "indexes"
INDEX_DIR.mkdir(parents=True, exist_ok=True)

# ─────────────────────────────────────────────────────────────
# Modèle d’embeddings Hugging Face
# (choisissez-en un autre si besoin)
# ─────────────────────────────────────────────────────────────
HF_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# ─────────────────────────────────────────────────────────────
# Device (CPU / GPU)
# ─────────────────────────────────────────────────────────────
DEVICE = "cpu"

# ─────────────────────────────────────────────────────────────
# FAISS & Matching paramètres
# ─────────────────────────────────────────────────────────────
FAISS_METRIC = "ip"          # inner-product (cosine après normalisation)
TOP_K_DEFAULT = 5            # nombre de résultats par défaut

# Poids du score composite (embeddings / skills / expérience)
WEIGHT_EMB   = 0.60
WEIGHT_SKILL = 0.30
WEIGHT_EXP   = 0.10