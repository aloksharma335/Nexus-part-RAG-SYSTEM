"""
Download dataset from Google Drive
"""

import gdown
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))
from config import GOOGLE_DRIVE_FILE_ID, RAW_DATA_PATH

def download_dataset():
    """Download Parts.csv from Google Drive"""
    
    print("=== Downloading Dataset ===")
    print(f"File ID: {GOOGLE_DRIVE_FILE_ID}")
    print(f"Destination: {RAW_DATA_PATH}")
    
    # Ensure directory exists
    RAW_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    # Construct Google Drive URL
    url = f"https://drive.google.com/uc?id={GOOGLE_DRIVE_FILE_ID}"
    
    try:
        # Download file
        gdown.download(url, str(RAW_DATA_PATH), quiet=False)
        print(f"\n✓ Dataset downloaded successfully to {RAW_DATA_PATH}")
        
        # Verify file exists and has content
        if RAW_DATA_PATH.exists():
            file_size = RAW_DATA_PATH.stat().st_size / (1024 * 1024)  # MB
            print(f"✓ File size: {file_size:.2f} MB")
            return True
        else:
            print("✗ Download failed - file not found")
            return False
            
    except Exception as e:
        print(f"✗ Error downloading dataset: {e}")
        return False

if __name__ == "__main__":
    success = download_dataset()
    sys.exit(0 if success else 1)
