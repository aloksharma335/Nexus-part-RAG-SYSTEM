"""
Complete setup script for NexusPart RAG System
Automates the entire setup process
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(cmd, description, cwd=None):
    """Run a command and display progress"""
    print(f"\n{'='*60}")
    print(f"📋 {description}")
    print(f"{'='*60}")
    print(f"Command: {cmd}")
    print()
    
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            cwd=cwd,
            capture_output=False,
            text=True
        )
        
        if result.returncode == 0:
            print(f"✅ {description} - SUCCESS")
            return True
        else:
            print(f"❌ {description} - FAILED (exit code: {result.returncode})")
            return False
    
    except Exception as e:
        print(f"❌ {description} - ERROR: {e}")
        return False

def main():
    """Run complete setup"""
    print("""
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║        NexusPart RAG System - Automated Setup           ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    base_dir = Path(__file__).parent.parent
    
    steps = [
        {
            'description': 'Step 1: Check Python Version',
            'cmd': 'python --version',
            'cwd': base_dir
        },
        {
            'description': 'Step 2: Check GPU Availability',
            'cmd': 'python scripts/check_gpu.py',
            'cwd': base_dir
        },
        {
            'description': 'Step 3: Install Python Dependencies',
            'cmd': 'pip install -r requirements.txt',
            'cwd': base_dir
        },
        {
            'description': 'Step 4: Download Dataset',
            'cmd': 'python data/download_data.py',
            'cwd': base_dir
        },
        {
            'description': 'Step 5: Run Exploratory Data Analysis',
            'cmd': 'python data/eda.py',
            'cwd': base_dir
        },
        {
            'description': 'Step 6: Preprocess Data',
            'cmd': 'python data/preprocessing.py',
            'cwd': base_dir
        },
        {
            'description': 'Step 7: Generate Embeddings',
            'cmd': 'python embeddings/generate_embeddings.py',
            'cwd': base_dir
        },
        {
            'description': 'Step 8: Build Vector Store',
            'cmd': 'python embeddings/vector_store.py',
            'cwd': base_dir
        }
    ]
    
    print("\n🚀 Starting automated setup...\n")
    print("This will take approximately 15-30 minutes depending on your hardware.\n")
    
    input("Press Enter to continue...")
    
    failed_steps = []
    
    for i, step in enumerate(steps, 1):
        success = run_command(
            step['cmd'],
            f"{step['description']} ({i}/{len(steps)})",
            step['cwd']
        )
        
        if not success:
            failed_steps.append(step['description'])
            
            response = input(f"\n⚠️  Step failed. Continue anyway? (y/n): ")
            if response.lower() != 'y':
                print("\n❌ Setup aborted")
                sys.exit(1)
    
    print("\n" + "="*60)
    
    if failed_steps:
        print("⚠️  Setup completed with errors:")
        for step in failed_steps:
            print(f"  - {step}")
    else:
        print("✅ Setup completed successfully!")
    
    print("\n" + "="*60)
    print("\n📝 Next Steps:")
    print("\n1. Setup Ollama (if not already done):")
    print("   python scripts/setup_ollama.py")
    print("\n2. Test the RAG pipeline:")
    print("   python rag/pipeline.py")
    print("\n3. Launch the Streamlit dashboard:")
    print("   streamlit run app.py")
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
