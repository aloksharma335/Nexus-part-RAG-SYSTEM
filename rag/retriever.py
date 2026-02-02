"""
Retriever module for semantic search
"""

import numpy as np
from sentence_transformers import SentenceTransformer
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))
from config import EMBEDDING_MODEL_NAME, DEVICE, TOP_K_RETRIEVAL
from embeddings.vector_store import VectorStore

class SemanticRetriever:
    """Semantic retrieval using embeddings and FAISS"""
    
    def __init__(self):
        """Initialize retriever with embedding model and vector store"""
        print("=== Initializing Semantic Retriever ===")
        
        # Load embedding model
        print(f"Loading embedding model: {EMBEDDING_MODEL_NAME}")
        self.embedding_model = SentenceTransformer(EMBEDDING_MODEL_NAME, device=DEVICE)
        print(f"✓ Model loaded on {DEVICE}")
        
        # Load vector store
        print("Loading vector store...")
        self.vector_store = VectorStore()
        self.vector_store.load_index()
        print("✓ Vector store loaded")
        
        stats = self.vector_store.get_statistics()
        print(f"  Total parts indexed: {stats['total_vectors']}")
        
    def retrieve(self, query, k=TOP_K_RETRIEVAL):
        """
        Retrieve top-k similar parts for a query
        
        Args:
            query: text query string
            k: number of results to return
        
        Returns:
            list of dictionaries with similarity scores and part metadata
        """
        # Generate query embedding
        query_embedding = self.embedding_model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True
        )
        
        # Search vector store
        results = self.vector_store.search(query_embedding, k=k)
        
        return results
    
    def format_results(self, results):
        """
        Format retrieval results for display or LLM context
        
        Args:
            results: list of retrieval results
        
        Returns:
            formatted string
        """
        formatted = []
        
        for i, result in enumerate(results, 1):
            score = result['similarity_score']
            metadata = result['metadata']
            
            # Extract key fields
            text = metadata.get('combined_text', 'N/A')
            part_id = metadata.get('part_id', 'N/A')
            
            formatted.append(
                f"Part {i} (ID: {part_id}, Similarity: {score:.3f}):\n"
                f"{text}\n"
            )
        
        return "\n".join(formatted)

def test_retriever():
    """Test retriever with sample queries"""
    print("\n=== Testing Retriever ===")
    
    retriever = SemanticRetriever()
    
    # Test queries
    test_queries = [
        "hydraulic pump",
        "bearing assembly",
        "electric motor controller"
    ]
    
    for query in test_queries:
        print(f"\n--- Query: '{query}' ---")
        results = retriever.retrieve(query, k=3)
        
        for i, result in enumerate(results, 1):
            print(f"\n{i}. Similarity: {result['similarity_score']:.4f}")
            text = result['metadata'].get('combined_text', 'N/A')
            print(f"   {text[:150]}...")
    
    print("\n✓ Retriever test complete")

if __name__ == "__main__":
    test_retriever()
