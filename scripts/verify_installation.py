"""
Verify NexusPart Installation
Checks all components and dependencies
"""

import sys
import importlib
from pathlib import Path

def check_python_version():
    """Check Python version"""
    print("="*60)
    print("1. Checking Python Version")
    print("="*60)
    
    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 11:
        print("✅ Python version is compatible")
        return True
    else:
        print("❌ Python 3.11+ required")
        return False

def check_dependencies():
    """Check required Python packages"""
    print("\n" + "="*60)
    print("2. Checking Dependencies")
    print("="*60)
    
    required_packages = {
        'torch': 'PyTorch',
        'sentence_transformers': 'Sentence Transformers',
        'faiss': 'FAISS',
        'streamlit': 'Streamlit',
        'pandas': 'Pandas',
        'numpy': 'NumPy',
        'plotly': 'Plotly',
        'gdown': 'gdown',
        'requests': 'Requests'
    }
    
    all_installed = True
    
    for package, name in required_packages.items():
        try:
            importlib.import_module(package)
            print(f"✅ {name}")
        except ImportError:
            print(f"❌ {name} - NOT INSTALLED")
            all_installed = False
    
    return all_installed

def check_project_structure():
    """Check project directory structure"""
    print("\n" + "="*60)
    print("3. Checking Project Structure")
    print("="*60)
    
    base_dir = Path(__file__).parent.parent
    
    required_dirs = [
        'data',
        'embeddings',
        'rag',
        'scripts',
        'logs'
    ]
    
    required_files = [
        'config.py',
        'app.py',
        'requirements.txt',
        'README.md',
        'data/download_data.py',
        'data/eda.py',
        'data/preprocessing.py',
        'embeddings/generate_embeddings.py',
        'embeddings/vector_store.py',
        'rag/retriever.py',
        'rag/llm_client.py',
        'rag/prompt_templates.py',
        'rag/pipeline.py'
    ]
    
    all_present = True
    
    print("\nDirectories:")
    for dir_name in required_dirs:
        dir_path = base_dir / dir_name
        if dir_path.exists():
            print(f"✅ {dir_name}/")
        else:
            print(f"❌ {dir_name}/ - MISSING")
            all_present = False
    
    print("\nKey Files:")
    for file_name in required_files:
        file_path = base_dir / file_name
        if file_path.exists():
            print(f"✅ {file_name}")
        else:
            print(f"❌ {file_name} - MISSING")
            all_present = False
    
    return all_present

def check_data_pipeline():
    """Check if data pipeline is complete"""
    print("\n" + "="*60)
    print("4. Checking Data Pipeline")
    print("="*60)
    
    base_dir = Path(__file__).parent.parent
    
    checks = {
        'Raw Data': base_dir / 'data' / 'raw' / 'Parts.csv',
        'Cleaned Data': base_dir / 'data' / 'processed' / 'Parts_cleaned.csv',
        'Embeddings': base_dir / 'embeddings' / 'embeddings.npy',
        'Metadata': base_dir / 'embeddings' / 'metadata.pkl',
        'FAISS Index': base_dir / 'embeddings' / 'faiss_index' / 'index.faiss'
    }
    
    all_complete = True
    
    for name, path in checks.items():
        if path.exists():
            size = path.stat().st_size / (1024*1024)  # MB
            print(f"✅ {name}: {size:.2f} MB")
        else:
            print(f"⚠️  {name}: Not found (run setup)")
            all_complete = False
    
    return all_complete

def check_ollama():
    """Check Ollama installation"""
    print("\n" + "="*60)
    print("5. Checking Ollama")
    print("="*60)
    
    try:
        import requests
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        
        if response.status_code == 200:
            models = response.json().get('models', [])
            print(f"✅ Ollama server running")
            print(f"   Models installed: {len(models)}")
            
            for model in models:
                print(f"   - {model['name']}")
            
            # Check for llama3
            has_llama3 = any('llama3' in m['name'] for m in models)
            if has_llama3:
                print("✅ Llama3 model available")
                return True
            else:
                print("⚠️  Llama3 not found (run: ollama pull llama3)")
                return False
        else:
            print("❌ Ollama server error")
            return False
    
    except Exception as e:
        print("❌ Ollama not running")
        print("   Start with: ollama serve")
        return False

def check_gpu():
    """Check GPU availability"""
    print("\n" + "="*60)
    print("6. Checking GPU")
    print("="*60)
    
    try:
        import torch
        
        if torch.cuda.is_available():
            print(f"✅ CUDA available")
            print(f"   GPU: {torch.cuda.get_device_name(0)}")
            print(f"   CUDA Version: {torch.version.cuda}")
            return True
        elif hasattr(torch.backends, 'mps') and torch.backends.mps.is_available():
            print(f"✅ MPS (Apple Silicon) available")
            return True
        else:
            print("⚠️  No GPU detected - will use CPU")
            print("   System will work but slower")
            return False
    
    except Exception as e:
        print(f"❌ Error checking GPU: {e}")
        return False

def generate_report():
    """Generate verification report"""
    print("\n" + "="*60)
    print("VERIFICATION SUMMARY")
    print("="*60)
    
    results = {
        'Python Version': check_python_version(),
        'Dependencies': check_dependencies(),
        'Project Structure': check_project_structure(),
        'Data Pipeline': check_data_pipeline(),
        'Ollama': check_ollama(),
        'GPU': check_gpu()
    }
    
    print("\n" + "="*60)
    print("RESULTS")
    print("="*60)
    
    for check, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{check}: {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "="*60)
    
    if all_passed:
        print("🎉 ALL CHECKS PASSED!")
        print("="*60)
        print("\nYour NexusPart system is ready to use!")
        print("\nNext steps:")
        print("  1. Launch dashboard: streamlit run app.py")
        print("  2. Enter a query and test the system")
        print("  3. Explore the code and documentation")
    else:
        print("⚠️  SOME CHECKS FAILED")
        print("="*60)
        print("\nPlease address the failed checks:")
        
        if not results['Dependencies']:
            print("\n  Install dependencies:")
            print("    pip install -r requirements.txt")
        
        if not results['Data Pipeline']:
            print("\n  Run data pipeline:")
            print("    python scripts/setup_complete.py")
        
        if not results['Ollama']:
            print("\n  Setup Ollama:")
            print("    python scripts/setup_ollama.py")
    
    print("\n" + "="*60)
    
    return all_passed

def main():
    """Run all verification checks"""
    print("""
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║        NexusPart Installation Verification              ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    success = generate_report()
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
