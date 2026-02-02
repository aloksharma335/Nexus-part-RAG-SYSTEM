"""
Ollama LLM Client for local inference
"""

import requests
import json
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))
from config import OLLAMA_BASE_URL, OLLAMA_MODEL, LLM_TEMPERATURE, LLM_MAX_TOKENS

class OllamaClient:
    """Client for interacting with local Ollama LLM"""
    
    def __init__(self, base_url=OLLAMA_BASE_URL, model=OLLAMA_MODEL):
        """
        Initialize Ollama client
        
        Args:
            base_url: Ollama server URL
            model: Model name (e.g., 'llama3', 'mistral')
        """
        self.base_url = base_url
        self.model = model
        self.api_url = f"{base_url}/api/generate"
        
    def check_connection(self):
        """Check if Ollama server is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                models = response.json().get('models', [])
                available_models = [m['name'] for m in models]
                print(f"✓ Connected to Ollama server")
                print(f"  Available models: {available_models}")
                
                # Check if our model is available
                model_available = any(self.model in m for m in available_models)
                if not model_available:
                    print(f"⚠ Warning: Model '{self.model}' not found")
                    print(f"  Run: ollama pull {self.model}")
                    return False
                return True
            else:
                print(f"✗ Ollama server returned status {response.status_code}")
                return False
        except requests.exceptions.ConnectionError:
            print(f"✗ Cannot connect to Ollama at {self.base_url}")
            print(f"  Make sure Ollama is running (ollama serve)")
            return False
        except Exception as e:
            print(f"✗ Error checking Ollama connection: {e}")
            return False
    
    def generate(self, prompt, temperature=LLM_TEMPERATURE, max_tokens=LLM_MAX_TOKENS, stream=False):
        """
        Generate text using Ollama
        
        Args:
            prompt: Input prompt
            temperature: Sampling temperature (0-1)
            max_tokens: Maximum tokens to generate
            stream: Whether to stream response
        
        Returns:
            Generated text or generator if streaming
        """
        payload = {
            "model": self.model,
            "prompt": prompt,
            "temperature": temperature,
            "num_predict": max_tokens,
            "stream": stream
        }
        
        try:
            if stream:
                return self._generate_stream(payload)
            else:
                # Increased timeout to 600s for CPU-based inference
                response = requests.post(self.api_url, json=payload, timeout=600)
                response.raise_for_status()
                result = response.json()
                return result.get('response', '')
        
        except requests.exceptions.Timeout:
            print("✗ Request timed out")
            return "Error: Request timed out. The model is taking longer than 5 minutes to respond. This is common on systems without a GPU during the first few queries."
        except requests.exceptions.ConnectionError:
            print("✗ Connection error")
            return "Error: Cannot connect to Ollama server. Make sure it's running."
        except Exception as e:
            print(f"✗ Error generating response: {e}")
            return f"Error: {str(e)}"
    
    def _generate_stream(self, payload):
        """Generate streaming response"""
        try:
            # Use a longer read timeout for CPU systems
            # (connect timeout, read timeout)
            timeout_config = (10, 600)
            print(f"DEBUG: Starting stream with timeout {timeout_config}")
            response = requests.post(self.api_url, json=payload, stream=True, timeout=timeout_config)
            response.raise_for_status()
            
            for line in response.iter_lines():
                if line:
                    chunk = json.loads(line)
                    if 'response' in chunk:
                        yield chunk['response']
                    if chunk.get('done', False):
                        break
        
        except Exception as e:
            yield f"Error: {str(e)}"

def test_ollama():
    """Test Ollama connection and generation"""
    print("=== Testing Ollama Client ===\n")
    
    client = OllamaClient()
    
    # Check connection
    if not client.check_connection():
        print("\n✗ Ollama test failed - server not available")
        return False
    
    # Test generation
    print("\n--- Testing Generation ---")
    test_prompt = "What is a hydraulic pump? Answer in one sentence."
    print(f"Prompt: {test_prompt}")
    print("Generating response...\n")
    
    response = client.generate(test_prompt, temperature=0.3, max_tokens=100)
    print(f"Response: {response}")
    
    if response and not response.startswith("Error:"):
        print("\n✓ Ollama test successful")
        return True
    else:
        print("\n✗ Ollama test failed")
        return False

if __name__ == "__main__":
    success = test_ollama()
    sys.exit(0 if success else 1)
