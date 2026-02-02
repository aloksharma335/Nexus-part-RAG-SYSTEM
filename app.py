"""
NexusPart: Industrial Supply Chain RAG System
Streamlit Dashboard for Part Substitution Recommendations
(Optimized for CPU Inference)
"""

import streamlit as st
import sys
from pathlib import Path
import time
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Add current directory to path
sys.path.append(str(Path(__file__).parent))

from config import APP_TITLE, APP_ICON, PAGE_CONFIG, get_system_info
from rag.pipeline import RAGPipeline

# Page configuration
st.set_page_config(**PAGE_CONFIG)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .part-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        border-left: 4px solid #1f77b4;
    }
    .similarity-score {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2ca02c;
    }
    .metric-card {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_pipeline():
    """Load RAG pipeline (cached)"""
    with st.spinner("🚀 Initializing RAG System..."):
        pipeline = RAGPipeline()
    return pipeline

def display_system_info():
    """Display system information in sidebar"""
    st.sidebar.markdown("### 🖥️ System Information")
    
    info = get_system_info()
    
    st.sidebar.markdown(f"**Device:** {info['device'].upper()}")
    st.sidebar.markdown(f"**GPU:** {info['gpu_name']}")
    st.sidebar.markdown(f"**Embedding Model:** {info['embedding_model'].split('/')[-1]}")
    st.sidebar.markdown(f"**LLM Model:** {info['llm_model']}")
    st.sidebar.markdown(f"**Top-K Retrieval:** {info['top_k']}")

def display_similarity_chart(retrieved_parts):
    """Display similarity scores as a bar chart"""
    if not retrieved_parts:
        return
    
    # Prepare data
    parts_data = []
    for i, part in enumerate(retrieved_parts, 1):
        score = part['similarity_score']
        part_id = part['metadata'].get('part_id', f'Part {i}')
        parts_data.append({
            'Part ID': str(part_id),
            'Similarity Score': score * 100,  # Convert to percentage
            'Rank': i
        })
    
    df = pd.DataFrame(parts_data)
    
    # Create bar chart
    fig = px.bar(
        df,
        x='Part ID',
        y='Similarity Score',
        title='Part Similarity Scores',
        labels={'Similarity Score': 'Similarity (%)'},
        color='Similarity Score',
        color_continuous_scale='Blues',
        text='Similarity Score'
    )
    
    fig.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
    fig.update_layout(
        showlegend=False,
        height=400,
        yaxis_range=[0, 105]
    )
    
    st.plotly_chart(fig, use_container_width=True)

def display_part_details(retrieved_parts):
    """Display detailed information about retrieved parts"""
    st.markdown("### 📦 Retrieved Parts Details")
    
    for i, part in enumerate(retrieved_parts, 1):
        score = part['similarity_score']
        metadata = part['metadata']
        
        with st.expander(f"**Part {i}** - Similarity: {score:.1%}", expanded=(i == 1)):
            # Display metadata
            col1, col2 = st.columns([1, 3])
            
            with col1:
                st.markdown(f"<div class='similarity-score'>{score:.1%}</div>", unsafe_allow_html=True)
                st.markdown("**Similarity Score**")
            
            with col2:
                # Display all metadata fields
                for key, value in metadata.items():
                    if key != 'combined_text' and key != 'text_length':
                        st.markdown(f"**{key.replace('_', ' ').title()}:** {value}")
            
            # Display combined text
            st.markdown("**Description:**")
            st.markdown(f"<div class='part-card'>{metadata.get('combined_text', 'N/A')}</div>", 
                       unsafe_allow_html=True)

def display_performance_metrics(metadata):
    """Display performance metrics"""
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.metric("Retrieval Time", f"{metadata['retrieval_time']:.2f}s")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.metric("Generation Time", f"{metadata['generation_time']:.2f}s")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col3:
        st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
        st.metric("Total Time", f"{metadata['total_time']:.2f}s")
        st.markdown("</div>", unsafe_allow_html=True)

def main():
    """Main Streamlit application"""
    
    # Header
    st.markdown(f"<div class='main-header'>{APP_ICON} {APP_TITLE}</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-header'>AI-Powered Part Substitution & Procurement Intelligence</div>", 
                unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.markdown("## ⚙️ Settings")
    
    # Top-K slider
    top_k = st.sidebar.slider(
        "Number of similar parts to retrieve",
        min_value=1,
        max_value=10,
        value=5,
        help="How many similar parts to show"
    )
    
    # Display system info
    display_system_info()
    
    # Instructions
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📖 How to Use")
    st.sidebar.markdown("""
    1. Enter your part query or description
    2. Click 'Search & Recommend'
    3. Review retrieved similar parts
    4. Read AI-generated recommendation
    """)
    
    # About
    st.sidebar.markdown("---")
    st.sidebar.markdown("### ℹ️ About")
    st.sidebar.markdown("""
    This system uses:
    - **Semantic Search** with embeddings
    - **FAISS** vector database
    - **Local LLM** (Ollama) for recommendations
    - **RAG** architecture for accurate responses
    """)
    
    # Load pipeline
    try:
        pipeline = load_pipeline()
    except Exception as e:
        st.error(f"❌ Failed to load RAG pipeline: {e}")
        st.info("Please ensure all data preprocessing steps are complete.")
        return
    
    # Main content
    st.markdown("---")
    
    # Query input
    query = st.text_area(
        "🔍 Enter your part query or description:",
        placeholder="e.g., 'Need replacement for hydraulic pump HP-2000' or 'Industrial bearing for high-temperature application'",
        height=100,
        help="Describe the part you're looking for or need a substitute for"
    )
    
    # Search button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        search_button = st.button("🚀 Search & Recommend", type="primary", use_container_width=True)
    
    # Process query
    if search_button and query.strip():
        with st.spinner("🔍 Searching database..."):
            try:
                # Step 1: Just retrieve parts first (fast)
                retrieval_start = time.time()
                retrieved_parts = pipeline.retriever.retrieve(query, k=top_k)
                retrieval_time = time.time() - retrieval_start
                
                # Create a placeholder for the streaming response
                st.markdown("---")
                st.markdown("### ⚡ Performance Metrics")
                # We'll fill this later with full metrics
                metric_placeholder = st.empty()
                
                st.markdown("---")
                st.markdown("### 📊 Similarity Analysis")
                display_similarity_chart(retrieved_parts)
                
                st.markdown("---")
                st.markdown("### 🤖 AI Recommendation")
                
                info = get_system_info()
                if not info['gpu_available']:
                    st.info("💡 **Tip**: Generation is running on CPU. The response will appear below as it's generated.")
                
                # Step 2: Stream the LLM response
                response_placeholder = st.empty()
                full_response = ""
                generation_start = time.time()
                
                for chunk in pipeline.query_stream(query, k=top_k):
                    full_response += chunk
                    response_placeholder.markdown(full_response + "▌")
                
                generation_time = time.time() - generation_start
                response_placeholder.markdown(full_response)
                
                # Finalize result
                total_time = retrieval_time + generation_time
                result = {
                    'query': query,
                    'response': full_response,
                    'retrieved_parts': retrieved_parts,
                    'metadata': {
                        'retrieval_time': retrieval_time,
                        'generation_time': generation_time,
                        'total_time': total_time,
                        'top_k': top_k
                    }
                }
                
                # Update metrics
                with metric_placeholder.container():
                    display_performance_metrics(result['metadata'])
                
                # Store in session state
                st.session_state['last_result'] = result
                
                # Prevent redundancy by stopping here
                st.markdown("---")
                display_part_details(retrieved_parts)
                return
                
            except Exception as e:
                st.error(f"❌ Error processing query: {e}")
                import traceback
                st.code(traceback.format_exc())
                return
    
    # Display results if available
    if 'last_result' in st.session_state:
        result = st.session_state['last_result']
        
        st.markdown("---")
        
        # Performance metrics
        st.markdown("### ⚡ Performance Metrics")
        display_performance_metrics(result['metadata'])
        
        st.markdown("---")
        
        # Similarity visualization
        st.markdown("### 📊 Similarity Analysis")
        display_similarity_chart(result['retrieved_parts'])
        
        st.markdown("---")
        
        # LLM Recommendation
        st.markdown("### 🤖 AI Recommendation")
        
        # Check if we need to show a warning for CPU
        info = get_system_info()
        if not info['gpu_available']:
            st.info("💡 **Tip**: Generation is running on CPU and might take 1-2 minutes. The response will appear below as it's generated.")
        
        # If we have a cached response that isn't an error, display it
        # Otherwise, if it was an error or a fresh search, we might want to re-run or show the error
        if result['response'].startswith("Error:"):
            st.error(result['response'])
            if st.button("🔄 Retry Recommendation"):
                with st.spinner("🤖 Retrying generation..."):
                    # Use streaming for retry
                    placeholder = st.empty()
                    full_response = ""
                    for chunk in pipeline.query_stream(result['query'], k=top_k):
                        full_response += chunk
                        placeholder.markdown(full_response + "▌")
                    placeholder.markdown(full_response)
                    # Update session state with new response
                    st.session_state['last_result']['response'] = full_response
                    st.rerun()
        else:
            # If it's a fresh search, use streaming (the pipeline.query call in main currently does non-streaming)
            # To handle both, we can check if 'generating' flag is set or if we want to always stream for fresh searches
            st.markdown(result['response'])
        
        st.markdown("---")
        
        # Part details
        display_part_details(result['retrieved_parts'])
        
    elif search_button:
        st.warning("⚠️ Please enter a query")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666;'>"
        "Built with ❤️ using Streamlit, FAISS, Sentence Transformers, and Ollama"
        "</div>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
