"""
FAISS Vector Store for Semantic Search
"""

import numpy as np
import faiss
import pickle
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))
from config import (
    EMBEDDINGS_PATH,
    METADATA_PATH,
    FAISS_INDEX_PATH,
    EMBEDDING_DIM,
    TOP_K_RETRIEVAL
)

class VectorStore:
    """FAISS-based vector store for semantic search"""
    
    def __init__(self):
        self.index = None
        self.metadata = None
        self.embeddings = None
        
    def build_index(self, embeddings, metadata):
        """
        Build FAISS index from embeddings
        
        Args:
            embeddings: numpy array of shape (n_samples, embedding_dim)
            metadata: list of dictionaries with part information
        """
        print("=== Building FAISS Index ===")
        
        self.embeddings = embeddings
        self.metadata = metadata
        
        # Get dimensions
        n_samples, dim = embeddings.shape
        print(f"Building index for {n_samples} vectors of dimension {dim}")
        
        # Create index
        # For small datasets (<100k), use Flat index (exact search)
        # For larger datasets, use IVF for faster approximate search
        if n_samples < 100000:
            print("Using IndexFlatIP (exact search with inner product)")
            self.index = faiss.IndexFlatIP(dim)  # Inner product (for normalized vectors = cosine similarity)
        else:
            print("Using IndexIVFFlat (approximate search)")
            quantizer = faiss.IndexFlatIP(dim)
            n_clusters = min(int(np.sqrt(n_samples)), 100)
            self.index = faiss.IndexIVFFlat(quantizer, dim, n_clusters)
            self.index.train(embeddings)
        
        # Add vectors to index
        self.index.add(embeddings)
        
        print(f"✓ Index built successfully")
        print(f"  Total vectors: {self.index.ntotal}")
        
    def save_index(self):
        """Save FAISS index and metadata to disk"""
        print(f"\n=== Saving FAISS Index ===")
        
        # Ensure directory exists
        FAISS_INDEX_PATH.mkdir(parents=True, exist_ok=True)
        
        # Save FAISS index
        index_file = FAISS_INDEX_PATH / "index.faiss"
        faiss.write_index(self.index, str(index_file))
        print(f"✓ Index saved to {index_file}")
        
        # Save metadata
        metadata_file = FAISS_INDEX_PATH / "metadata.pkl"
        with open(metadata_file, 'wb') as f:
            pickle.dump(self.metadata, f)
        print(f"✓ Metadata saved to {metadata_file}")
        
        # Save embeddings for reference
        embeddings_file = FAISS_INDEX_PATH / "embeddings.npy"
        np.save(embeddings_file, self.embeddings)
        print(f"✓ Embeddings saved to {embeddings_file}")
        
    def load_index(self):
        """Load FAISS index and metadata from disk"""
        print("=== Loading FAISS Index ===")
        
        # Load FAISS index
        index_file = FAISS_INDEX_PATH / "index.faiss"
        self.index = faiss.read_index(str(index_file))
        print(f"✓ Index loaded from {index_file}")
        print(f"  Total vectors: {self.index.ntotal}")
        
        # Load metadata
        metadata_file = FAISS_INDEX_PATH / "metadata.pkl"
        with open(metadata_file, 'rb') as f:
            self.metadata = pickle.load(f)
        print(f"✓ Metadata loaded: {len(self.metadata)} records")
        
        # Load embeddings
        embeddings_file = FAISS_INDEX_PATH / "embeddings.npy"
        self.embeddings = np.load(embeddings_file)
        print(f"✓ Embeddings loaded: {self.embeddings.shape}")
        
    def search(self, query_embedding, k=TOP_K_RETRIEVAL):
        """
        Search for top-k similar vectors
        
        Args:
            query_embedding: numpy array of shape (embedding_dim,) or (1, embedding_dim)
            k: number of results to return
        
        Returns:
            list of dictionaries with similarity scores and metadata
        """
        # Ensure query is 2D
        if query_embedding.ndim == 1:
            query_embedding = query_embedding.reshape(1, -1)
        
        # Normalize query embedding (for cosine similarity)
        faiss.normalize_L2(query_embedding)
        
        # Search
        distances, indices = self.index.search(query_embedding, k)
        
        # Prepare results
        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx != -1:  # Valid result
                result = {
                    'similarity_score': float(dist),  # Cosine similarity (0-1)
                    'metadata': self.metadata[idx]
                }
                results.append(result)
        
        return results
    
    def get_statistics(self):
        """Get index statistics"""
        return {
            'total_vectors': self.index.ntotal if self.index else 0,
            'dimension': EMBEDDING_DIM,
            'metadata_count': len(self.metadata) if self.metadata else 0
        }

def build_vector_store():
    """Build and save FAISS vector store from embeddings"""
    try:
        # Load embeddings and metadata
        print("=== Loading Embeddings ===")
        embeddings = np.load(EMBEDDINGS_PATH)
        print(f"✓ Loaded embeddings: {embeddings.shape}")
        
        with open(METADATA_PATH, 'rb') as f:
            metadata = pickle.load(f)
        print(f"✓ Loaded metadata: {len(metadata)} records")
        
        # Create vector store
        vector_store = VectorStore()
        
        # Build index
        vector_store.build_index(embeddings, metadata)
        
        # Save index
        vector_store.save_index()
        
        print("\n=== Vector Store Build Complete ===")
        print(f"✓ FAISS index ready for semantic search")
        
        return True
        
    except Exception as e:
        print(f"✗ Error building vector store: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_vector_store():
    """Test vector store with a sample query"""
    print("\n=== Testing Vector Store ===")
    
    try:
        # Load vector store
        vector_store = VectorStore()
        vector_store.load_index()
        
        # Get a random embedding as query
        random_idx = np.random.randint(0, len(vector_store.embeddings))
        query_embedding = vector_store.embeddings[random_idx]
        
        print(f"\nTest query using embedding at index {random_idx}")
        
        # Search
        results = vector_store.search(query_embedding, k=5)
        
        print(f"\nTop 5 similar parts:")
        for i, result in enumerate(results, 1):
            print(f"\n{i}. Similarity: {result['similarity_score']:.4f}")
            metadata = result['metadata']
            if 'combined_text' in metadata:
                print(f"   Text: {metadata['combined_text'][:100]}...")
        
        print("\n✓ Vector store test successful")
        return True
        
    except Exception as e:
        print(f"✗ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    # Build vector store
    if build_vector_store():
        # Test it
        test_vector_store()
    else:
        sys.exit(1)
