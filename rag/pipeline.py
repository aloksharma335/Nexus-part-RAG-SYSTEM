"""
End-to-end RAG Pipeline
Orchestrates retrieval and generation for part substitution
"""

import time
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from rag.retriever import SemanticRetriever
from rag.llm_client import OllamaClient
from rag.prompt_templates import create_substitution_prompt
from config import TOP_K_RETRIEVAL

class RAGPipeline:
    """End-to-end RAG pipeline for part substitution"""
    
    def __init__(self):
        """Initialize RAG pipeline components"""
        print("=== Initializing RAG Pipeline ===")
        
        # Initialize retriever
        print("\n1. Loading Retriever...")
        self.retriever = SemanticRetriever()
        
        # Initialize LLM client
        print("\n2. Connecting to LLM...")
        self.llm_client = OllamaClient()
        
        if not self.llm_client.check_connection():
            print("\n⚠ Warning: Ollama not available. Retrieval will work but generation will fail.")
            print("  To enable LLM: Install Ollama and run 'ollama pull llama3'")
        
        print("\n✓ RAG Pipeline ready")
    
    def query(self, user_query, k=TOP_K_RETRIEVAL, return_metadata=False):
        """
        Process a user query through the RAG pipeline
        
        Args:
            user_query: User's question or part search query
            k: Number of similar parts to retrieve
            return_metadata: Whether to return timing and retrieval info
        
        Returns:
            dict with response, retrieved_parts, and optional metadata
        """
        start_time = time.time()
        
        # Step 1: Retrieve similar parts
        print(f"\n🔍 Retrieving top {k} similar parts...")
        retrieval_start = time.time()
        retrieved_parts = self.retriever.retrieve(user_query, k=k)
        retrieval_time = time.time() - retrieval_start
        
        print(f"✓ Retrieved {len(retrieved_parts)} parts in {retrieval_time:.2f}s")
        
        # Step 2: Generate LLM response
        print("🤖 Generating recommendation...")
        generation_start = time.time()
        
        # Create prompt
        prompt = create_substitution_prompt(user_query, retrieved_parts)
        
        # Generate response
        llm_response = self.llm_client.generate(prompt)
        generation_time = time.time() - generation_start
        
        print(f"✓ Generated response in {generation_time:.2f}s")
        
        total_time = time.time() - start_time
        
        # Prepare result
        result = {
            'query': user_query,
            'response': llm_response,
            'retrieved_parts': retrieved_parts,
            'num_parts_retrieved': len(retrieved_parts)
        }
        
        if return_metadata:
            result['metadata'] = {
                'retrieval_time': retrieval_time,
                'generation_time': generation_time,
                'total_time': total_time,
                'top_k': k
            }
        
        return result
    
    def query_stream(self, user_query, k=TOP_K_RETRIEVAL):
        """
        Process query with streaming LLM response
        
        Args:
            user_query: User's question
            k: Number of similar parts to retrieve
        
        Yields:
            Chunks of LLM response
        """
        # Retrieve parts
        retrieved_parts = self.retriever.retrieve(user_query, k=k)
        
        # Create prompt
        prompt = create_substitution_prompt(user_query, retrieved_parts)
        
        # Stream response
        for chunk in self.llm_client.generate(prompt, stream=True):
            yield chunk

def test_pipeline():
    """Test RAG pipeline with sample queries"""
    print("\n" + "="*60)
    print("Testing RAG Pipeline")
    print("="*60)
    
    # Initialize pipeline
    pipeline = RAGPipeline()
    
    # Test queries
    test_queries = [
        "I need a replacement for a hydraulic pump",
        "Looking for industrial bearing for high-speed application",
        "Electric motor controller for 3-phase system"
    ]
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{'='*60}")
        print(f"Test Query {i}: {query}")
        print('='*60)
        
        # Run query
        result = pipeline.query(query, k=3, return_metadata=True)
        
        # Display results
        print(f"\n--- Retrieved Parts ---")
        for j, part in enumerate(result['retrieved_parts'], 1):
            score = part['similarity_score']
            text = part['metadata'].get('combined_text', 'N/A')
            print(f"\n{j}. Similarity: {score:.3f}")
            print(f"   {text[:120]}...")
        
        print(f"\n--- LLM Recommendation ---")
        print(result['response'])
        
        print(f"\n--- Performance Metrics ---")
        metadata = result['metadata']
        print(f"Retrieval Time: {metadata['retrieval_time']:.2f}s")
        print(f"Generation Time: {metadata['generation_time']:.2f}s")
        print(f"Total Time: {metadata['total_time']:.2f}s")
        
        if i < len(test_queries):
            print("\n" + "-"*60)
            input("Press Enter for next query...")
    
    print("\n✓ Pipeline test complete")

if __name__ == "__main__":
    test_pipeline()
