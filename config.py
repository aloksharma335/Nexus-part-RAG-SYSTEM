"""
Configuration file for NexusPart RAG System
Centralized settings for models, paths, and system parameters
"""

import os
from pathlib import Path
import torch

# Project Paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EMBEDDINGS_DIR = BASE_DIR / "embeddings"
MODELS_DIR = BASE_DIR / "models"
LOGS_DIR = BASE_DIR / "logs"

# Create directories if they don't exist
for dir_path in [RAW_DATA_DIR, PROCESSED_DATA_DIR, EMBEDDINGS_DIR, MODELS_DIR, LOGS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# Data Configuration
GOOGLE_DRIVE_FILE_ID = "1_ZfJfcgWNSyAMKZRcwmolG5TwRWWaWfV"
RAW_DATA_PATH = RAW_DATA_DIR / "Parts.csv"
CLEANED_DATA_PATH = PROCESSED_DATA_DIR / "Parts_cleaned.csv"

# Embedding Model Configuration
EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"  # Fast and efficient
# Alternative: "sentence-transformers/all-mpnet-base-v2"  # Higher quality, slower
EMBEDDING_DIM = 384  # Dimension for all-MiniLM-L6-v2
BATCH_SIZE = 32

# Vector Database Configuration
FAISS_INDEX_PATH = EMBEDDINGS_DIR / "faiss_index"
EMBEDDINGS_PATH = EMBEDDINGS_DIR / "embeddings.npy"
METADATA_PATH = EMBEDDINGS_DIR / "metadata.pkl"
TOP_K_RETRIEVAL = 5  # Number of similar parts to retrieve

# LLM Configuration
OLLAMA_MODEL = "gemma3:4b"  # Using existing model found in verification
OLLAMA_BASE_URL = "http://localhost:11434"
LLM_TEMPERATURE = 0.3  # Lower for more deterministic responses
LLM_MAX_TOKENS = 512

# Device Configuration
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
USE_GPU = torch.cuda.is_available()

# Text Processing
MAX_TEXT_LENGTH = 512
MIN_TEXT_LENGTH = 10

# Streamlit Configuration
APP_TITLE = "NexusPart: Industrial Supply Chain RAG System"
APP_ICON = "🔧"
PAGE_CONFIG = {
    "page_title": APP_TITLE,
    "page_icon": APP_ICON,
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Evaluation Metrics
EVAL_QUERIES_PATH = BASE_DIR / "evaluation" / "test_queries.json"
METRICS_LOG_PATH = LOGS_DIR / "metrics.json"

# System Information
def get_system_info():
    """Return system configuration information"""
    return {
        "device": DEVICE,
        "gpu_available": USE_GPU,
        "gpu_name": torch.cuda.get_device_name(0) if USE_GPU else "N/A",
        "embedding_model": EMBEDDING_MODEL_NAME,
        "llm_model": OLLAMA_MODEL,
        "top_k": TOP_K_RETRIEVAL
    }

if __name__ == "__main__":
    print("=== NexusPart Configuration ===")
    info = get_system_info()
    for key, value in info.items():
        print(f"{key}: {value}")
