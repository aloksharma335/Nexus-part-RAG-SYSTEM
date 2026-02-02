"""
Setup and verify Ollama installation
"""

import subprocess
import sys
import requests
import time

def check_ollama_installed():
    """Check if Ollama is installed"""
    print("=== Checking Ollama Installation ===\n")
    
    try:
        result = subprocess.run(['ollama', '--version'], 
                              capture_output=True, 
                              text=True, 
                              timeout=5)
        
        if result.returncode == 0:
            version = result.stdout.strip()
            print(f"✓ Ollama installed: {version}")
            return True
        else:
            print("✗ Ollama command failed")
            return False
    
    except FileNotFoundError:
        print("✗ Ollama not found")
        print("\nTo install Ollama:")
        print("  Windows: Download from https://ollama.ai/download")
        print("  Mac: brew install ollama")
        print("  Linux: curl https://ollama.ai/install.sh | sh")
        return False
    
    except Exception as e:
        print(f"✗ Error checking Ollama: {e}")
        return False

def check_ollama_running():
    """Check if Ollama server is running"""
    print("\n=== Checking Ollama Server ===\n")
    
    try:
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        if response.status_code == 200:
            print("✓ Ollama server is running")
            return True
        else:
            print(f"✗ Ollama server returned status {response.status_code}")
            return False
    
    except requests.exceptions.ConnectionError:
        print("✗ Ollama server not running")
        print("\nTo start Ollama server:")
        print("  Run: ollama serve")
        print("  (Or it may start automatically on some systems)")
        return False
    
    except Exception as e:
        print(f"✗ Error connecting to Ollama: {e}")
        return False

def list_models():
    """List available Ollama models"""
    print("\n=== Available Models ===\n")
    
    try:
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        if response.status_code == 200:
            data = response.json()
            models = data.get('models', [])
            
            if models:
                print(f"Found {len(models)} model(s):")
                for model in models:
                    name = model.get('name', 'Unknown')
                    size = model.get('size', 0) / (1024**3)  # Convert to GB
                    print(f"  - {name} ({size:.2f} GB)")
                return [m['name'] for m in models]
            else:
                print("No models installed")
                return []
        else:
            print("Could not retrieve models")
            return []
    
    except Exception as e:
        print(f"Error listing models: {e}")
        return []

def pull_model(model_name='llama3'):
    """Pull a model from Ollama"""
    print(f"\n=== Pulling Model: {model_name} ===\n")
    print("This may take several minutes depending on model size and internet speed...")
    
    try:
        # Use subprocess to show progress
        process = subprocess.Popen(
            ['ollama', 'pull', model_name],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1
        )
        
        # Stream output
        for line in process.stdout:
            print(line, end='')
        
        process.wait()
        
        if process.returncode == 0:
            print(f"\n✓ Model '{model_name}' pulled successfully")
            return True
        else:
            print(f"\n✗ Failed to pull model '{model_name}'")
            return False
    
    except Exception as e:
        print(f"✗ Error pulling model: {e}")
        return False

def test_inference(model_name='llama3'):
    """Test model inference"""
    print(f"\n=== Testing Inference with {model_name} ===\n")
    
    try:
        payload = {
            "model": model_name,
            "prompt": "What is a hydraulic pump? Answer in one sentence.",
            "stream": False
        }
        
        print("Sending test prompt...")
        response = requests.post(
            'http://localhost:11434/api/generate',
            json=payload,
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            answer = result.get('response', '')
            print(f"\nModel Response:\n{answer}\n")
            print("✓ Inference test successful")
            return True
        else:
            print(f"✗ Inference failed with status {response.status_code}")
            return False
    
    except Exception as e:
        print(f"✗ Inference test failed: {e}")
        return False

def main():
    """Run complete Ollama setup and verification"""
    print("="*60)
    print("Ollama Setup & Verification")
    print("="*60)
    
    # Check installation
    if not check_ollama_installed():
        print("\n❌ Please install Ollama first")
        return False
    
    # Check if running
    if not check_ollama_running():
        print("\n❌ Please start Ollama server (ollama serve)")
        return False
    
    # List models
    models = list_models()
    
    # Check if llama3 is available
    target_model = 'llama3'
    has_model = any(target_model in m for m in models)
    
    if not has_model:
        print(f"\n⚠ Model '{target_model}' not found")
        response = input(f"Would you like to pull '{target_model}' now? (y/n): ")
        
        if response.lower() == 'y':
            if not pull_model(target_model):
                print("\n❌ Failed to pull model")
                return False
        else:
            print("\n⚠ Skipping model pull")
            print(f"  To pull later: ollama pull {target_model}")
            return False
    
    # Test inference
    if not test_inference(target_model):
        print("\n❌ Inference test failed")
        return False
    
    print("\n" + "="*60)
    print("✅ Ollama setup complete and verified!")
    print("="*60)
    print(f"\nYou can now use the RAG system with model: {target_model}")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
