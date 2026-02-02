"""
Generate embeddings for parts using Hugging Face Sentence Transformers
"""

import pandas as pd
import numpy as np
import torch
from sentence_transformers import SentenceTransformer
from tqdm import tqdm
import sys
from pathlib import Path
import pickle

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))
from config import (
    CLEANED_DATA_PATH, 
    EMBEDDING_MODEL_NAME, 
    EMBEDDINGS_PATH, 
    METADATA_PATH,
    BATCH_SIZE,
    DEVICE
)

def load_cleaned_data():
    """Load cleaned parts dataset"""
    print("=== Loading Cleaned Data ===")
    df = pd.read_csv(CLEANED_DATA_PATH)
    print(f"✓ Loaded {len(df)} parts")
    return df

def initialize_model():
    """Initialize Sentence Transformer model"""
    print(f"\n=== Initializing Embedding Model ===")
    print(f"Model: {EMBEDDING_MODEL_NAME}")
    print(f"Device: {DEVICE}")
    
    model = SentenceTransformer(EMBEDDING_MODEL_NAME, device=DEVICE)
    
    # Get model info
    embedding_dim = model.get_sentence_embedding_dimension()
    print(f"✓ Model loaded successfully")
    print(f"  Embedding dimension: {embedding_dim}")
    print(f"  Max sequence length: {model.max_seq_length}")
    
    return model

def generate_embeddings(model, texts, batch_size=BATCH_SIZE):
    """
    Generate embeddings for a list of texts
    
    Args:
        model: SentenceTransformer model
        texts: List of text strings
        batch_size: Batch size for encoding
    
    Returns:
        numpy array of embeddings
    """
    print(f"\n=== Generating Embeddings ===")
    print(f"Total texts: {len(texts)}")
    print(f"Batch size: {batch_size}")
    
    # Convert texts to list if needed
    texts = texts.tolist() if isinstance(texts, pd.Series) else texts
    
    # Generate embeddings with progress bar
    embeddings = model.encode(
        texts,
        batch_size=batch_size,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True  # L2 normalization for cosine similarity
    )
    
    print(f"✓ Generated embeddings with shape: {embeddings.shape}")
    
    return embeddings

def save_embeddings(embeddings, metadata):
    """
    Save embeddings and metadata to disk
    
    Args:
        embeddings: numpy array of embeddings
        metadata: DataFrame with part information
    """
    print(f"\n=== Saving Embeddings ===")
    
    # Ensure directory exists
    EMBEDDINGS_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    # Save embeddings as numpy array
    np.save(EMBEDDINGS_PATH, embeddings)
    print(f"✓ Embeddings saved to {EMBEDDINGS_PATH}")
    print(f"  Shape: {embeddings.shape}")
    print(f"  Size: {EMBEDDINGS_PATH.stat().st_size / (1024*1024):.2f} MB")
    
    # Save metadata as pickle
    with open(METADATA_PATH, 'wb') as f:
        pickle.dump(metadata, f)
    print(f"✓ Metadata saved to {METADATA_PATH}")
    print(f"  Records: {len(metadata)}")

def verify_embeddings():
    """Verify saved embeddings can be loaded"""
    print(f"\n=== Verifying Saved Embeddings ===")
    
    try:
        # Load embeddings
        embeddings = np.load(EMBEDDINGS_PATH)
        print(f"✓ Embeddings loaded: {embeddings.shape}")
        
        # Load metadata
        with open(METADATA_PATH, 'rb') as f:
            metadata = pickle.load(f)
        print(f"✓ Metadata loaded: {len(metadata)} records")
        
        # Verify alignment
        assert len(embeddings) == len(metadata), "Mismatch between embeddings and metadata!"
        print(f"✓ Embeddings and metadata are aligned")
        
        # Show sample
        print(f"\nSample embedding (first 10 dimensions):")
        print(embeddings[0][:10])
        
        return True
        
    except Exception as e:
        print(f"✗ Verification failed: {e}")
        return False

def main():
    """Run complete embedding generation pipeline"""
    try:
        # Load data
        df = load_cleaned_data()
        
        # Initialize model
        model = initialize_model()
        
        # Generate embeddings for combined_text
        embeddings = generate_embeddings(model, df['combined_text'])
        
        # Prepare metadata (all columns except combined_text for storage)
        metadata = df.to_dict('records')
        
        # Save embeddings and metadata
        save_embeddings(embeddings, metadata)
        
        # Verify
        if verify_embeddings():
            print("\n=== Embedding Generation Complete ===")
            print(f"✓ {len(embeddings)} embeddings ready for vector database")
        else:
            print("\n✗ Verification failed")
            sys.exit(1)
        
    except Exception as e:
        print(f"✗ Error during embedding generation: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
