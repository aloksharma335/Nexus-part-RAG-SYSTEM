"""
Safe app launcher - checks dependencies before starting
"""

import sys
import subprocess

def check_dependencies():
    """Check if required packages are installed"""
    required = [
        'streamlit',
        'sentence_transformers',
        'faiss',
        'pandas',
        'numpy',
        'plotly'
    ]
    
    missing = []
    
    for package in required:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    return missing

def main():
    print("="*60)
    print("NexusPart - Checking Dependencies")
    print("="*60)
    
    missing = check_dependencies()
    
    if missing:
        print("\n❌ Missing dependencies:")
        for pkg in missing:
            print(f"  - {pkg}")
        
        print("\n📦 Installing missing packages...")
        print("This may take a few minutes...\n")
        
        # Install requirements
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'],
            capture_output=False
        )
        
        if result.returncode != 0:
            print("\n❌ Installation failed!")
            print("Please run manually: pip install -r requirements.txt")
            return False
        
        print("\n✅ Dependencies installed!")
    else:
        print("\n✅ All dependencies installed!")
    
    print("\n" + "="*60)
    print("Launching Streamlit Dashboard...")
    print("="*60)
    print("\nNote: The app will show errors until you:")
    print("  1. Run: python data/download_data.py")
    print("  2. Run: python data/preprocessing.py")
    print("  3. Run: python embeddings/generate_embeddings.py")
    print("  4. Run: python embeddings/vector_store.py")
    print("  5. Setup Ollama: python scripts/setup_ollama.py")
    print("\nOr run all at once: python scripts/setup_complete.py")
    print("\n" + "="*60 + "\n")
    
    # Launch streamlit
    subprocess.run([sys.executable, '-m', 'streamlit', 'run', 'app.py'])

if __name__ == "__main__":
    main()
