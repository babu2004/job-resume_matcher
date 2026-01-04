from sentence_transformers import SentenceTransformer
from typing import Dict
import numpy as np

_model = None

resume_embeddings: Dict[str, np.ndarray] = {}
job_embeddings: Dict[str, np.ndarray] = {}


def load_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def _check_model_loaded():
    if _model is None:
        raise RuntimeError("Model not loaded. Call load_model() at startup.")


def generate_resume_embedding(resume_id: str, text: str) -> np.ndarray:
    if not text:
        raise ValueError("Resume text is empty")

    _check_model_loaded()

    embedding = _model.encode(text)
    resume_embeddings[resume_id] = embedding
    return embedding


def generate_job_embedding(job_id: str, text: str) -> np.ndarray:
    if not text:
        raise ValueError("Job description text is empty")

    _check_model_loaded()

    embedding = _model.encode(text)
    job_embeddings[job_id] = embedding
    return embedding
