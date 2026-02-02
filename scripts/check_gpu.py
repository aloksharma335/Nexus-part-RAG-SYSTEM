"""
Check GPU availability and system specifications
"""

import torch
import sys
from pathlib import Path

def check_cuda():
    """Check CUDA availability and GPU information"""
    print("=== GPU/CUDA Check ===\n")
    
    print(f"PyTorch Version: {torch.__version__}")
    print(f"CUDA Available: {torch.cuda.is_available()}")
    
    if torch.cuda.is_available():
        print(f"CUDA Version: {torch.version.cuda}")
        print(f"Number of GPUs: {torch.cuda.device_count()}")
        
        for i in range(torch.cuda.device_count()):
            print(f"\nGPU {i}:")
            print(f"  Name: {torch.cuda.get_device_name(i)}")
            print(f"  Compute Capability: {torch.cuda.get_device_capability(i)}")
            
            # Memory info
            total_memory = torch.cuda.get_device_properties(i).total_memory / (1024**3)
            print(f"  Total Memory: {total_memory:.2f} GB")
            
            if torch.cuda.is_initialized():
                allocated = torch.cuda.memory_allocated(i) / (1024**3)
                cached = torch.cuda.memory_reserved(i) / (1024**3)
                print(f"  Allocated Memory: {allocated:.2f} GB")
                print(f"  Cached Memory: {cached:.2f} GB")
        
        print("\n✓ GPU acceleration available")
        return True
    else:
        print("\n⚠ No GPU detected - will use CPU")
        print("  For faster inference, consider:")
        print("  - Installing CUDA-compatible PyTorch")
        print("  - Using a machine with NVIDIA GPU")
        return False

def check_mps():
    """Check Apple Metal Performance Shaders (for Mac)"""
    if hasattr(torch.backends, 'mps'):
        print("\n=== MPS (Apple Silicon) Check ===\n")
        mps_available = torch.backends.mps.is_available()
        print(f"MPS Available: {mps_available}")
        
        if mps_available:
            print("✓ Can use Apple Silicon GPU acceleration")
            return True
    return False

def get_recommended_settings():
    """Get recommended settings based on hardware"""
    print("\n=== Recommended Settings ===\n")
    
    if torch.cuda.is_available():
        device = "cuda"
        batch_size = 64
        print("Device: CUDA (GPU)")
        print(f"Recommended Batch Size: {batch_size}")
        print("Expected Performance: Fast (GPU-accelerated)")
    elif hasattr(torch.backends, 'mps') and torch.backends.mps.is_available():
        device = "mps"
        batch_size = 32
        print("Device: MPS (Apple Silicon)")
        print(f"Recommended Batch Size: {batch_size}")
        print("Expected Performance: Good (GPU-accelerated)")
    else:
        device = "cpu"
        batch_size = 16
        print("Device: CPU")
        print(f"Recommended Batch Size: {batch_size}")
        print("Expected Performance: Moderate (CPU-only)")
    
    print(f"\nUpdate config.py with:")
    print(f"  DEVICE = '{device}'")
    print(f"  BATCH_SIZE = {batch_size}")

def main():
    """Run all checks"""
    has_cuda = check_cuda()
    has_mps = check_mps()
    get_recommended_settings()
    
    print("\n" + "="*50)
    if has_cuda or has_mps:
        print("✓ System ready for GPU-accelerated inference")
    else:
        print("⚠ System will use CPU (slower but functional)")
    print("="*50)

if __name__ == "__main__":
    main()
