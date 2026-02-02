"""
Data Preprocessing Pipeline
Cleans and prepares parts data for embedding generation
"""

import pandas as pd
import numpy as np
import re
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))
from config import RAW_DATA_PATH, CLEANED_DATA_PATH, MIN_TEXT_LENGTH

def load_data():
    """Load raw dataset"""
    print("=== Loading Raw Data ===")
    # CSV uses semicolon delimiter
    df = pd.read_csv(
        RAW_DATA_PATH,
        delimiter=';',
        on_bad_lines='warn',
        encoding='utf-8',
        low_memory=False
    )
    print(f"✓ Loaded {len(df)} rows")
    return df

def normalize_text(text):
    """
    Normalize text data
    - Convert to lowercase
    - Remove extra whitespace
    - Remove special characters (keep alphanumeric, spaces, hyphens)
    - Strip leading/trailing whitespace
    """
    if pd.isna(text):
        return ""
    
    text = str(text)
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    # Remove special characters but keep alphanumeric, spaces, hyphens, and periods
    text = re.sub(r'[^a-z0-9\s\-\.]', ' ', text)
    
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)
    
    # Strip
    text = text.strip()
    
    return text

def clean_dataset(df):
    """Apply cleaning transformations to dataset"""
    print("\n=== Cleaning Dataset ===")
    
    df_clean = df.copy()
    initial_count = len(df_clean)
    
    # Identify text columns (assuming all object types are text)
    text_columns = df_clean.select_dtypes(include=['object']).columns.tolist()
    print(f"Text columns to clean: {text_columns}")
    
    # Apply text normalization to all text columns
    for col in text_columns:
        print(f"  Cleaning column: {col}")
        df_clean[col] = df_clean[col].apply(normalize_text)
    
    # Create a combined text field for embedding (concatenate all text columns)
    print("\n  Creating combined text field...")
    df_clean['combined_text'] = df_clean[text_columns].apply(
        lambda row: ' '.join([str(val) for val in row if val]), 
        axis=1
    )
    
    # Remove rows with empty or very short combined text
    print(f"  Filtering rows with text length < {MIN_TEXT_LENGTH} characters...")
    df_clean['text_length'] = df_clean['combined_text'].str.len()
    df_clean = df_clean[df_clean['text_length'] >= MIN_TEXT_LENGTH].copy()
    
    # Remove duplicates based on combined text
    print("  Removing duplicate parts...")
    before_dedup = len(df_clean)
    df_clean = df_clean.drop_duplicates(subset=['combined_text'], keep='first')
    after_dedup = len(df_clean)
    print(f"    Removed {before_dedup - after_dedup} duplicates")
    
    # Reset index
    df_clean = df_clean.reset_index(drop=True)
    
    # Add unique ID if not present
    if 'part_id' not in df_clean.columns:
        df_clean.insert(0, 'part_id', range(len(df_clean)))
    
    print(f"\n✓ Cleaning complete:")
    print(f"  Initial rows: {initial_count}")
    print(f"  Final rows: {len(df_clean)}")
    print(f"  Removed: {initial_count - len(df_clean)} ({(initial_count - len(df_clean))/initial_count*100:.2f}%)")
    
    return df_clean

def validate_cleaned_data(df):
    """Validate cleaned dataset"""
    print("\n=== Validating Cleaned Data ===")
    
    # Check for missing combined_text
    missing_text = df['combined_text'].isna().sum()
    print(f"Missing combined_text: {missing_text}")
    
    # Check text length distribution
    text_lengths = df['combined_text'].str.len()
    print(f"Text length stats:")
    print(f"  Min: {text_lengths.min()}")
    print(f"  Max: {text_lengths.max()}")
    print(f"  Mean: {text_lengths.mean():.2f}")
    print(f"  Median: {text_lengths.median():.2f}")
    
    # Sample cleaned data
    print(f"\nSample cleaned records:")
    for idx, row in df.head(3).iterrows():
        print(f"\n  Part {idx}:")
        print(f"    Combined Text: {row['combined_text'][:150]}...")
        print(f"    Length: {len(row['combined_text'])} chars")
    
    print("\n✓ Validation complete")

def save_cleaned_data(df):
    """Save cleaned dataset"""
    print(f"\n=== Saving Cleaned Data ===")
    
    # Ensure directory exists
    CLEANED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    # Save to CSV
    df.to_csv(CLEANED_DATA_PATH, index=False)
    print(f"✓ Saved to {CLEANED_DATA_PATH}")
    
    # Save summary statistics
    summary_path = CLEANED_DATA_PATH.parent / "cleaning_summary.txt"
    with open(summary_path, 'w', encoding='utf-8') as f:
        f.write("=== Data Cleaning Summary ===\n\n")
        f.write(f"Output file: {CLEANED_DATA_PATH}\n")
        f.write(f"Total parts: {len(df)}\n")
        f.write(f"Columns: {df.columns.tolist()}\n\n")
        f.write("Text Length Statistics:\n")
        f.write(df['text_length'].describe().to_string())
    
    print(f"✓ Summary saved to {summary_path}")

def main():
    """Run complete preprocessing pipeline"""
    try:
        # Load data
        df = load_data()
        
        # Clean data
        df_clean = clean_dataset(df)
        
        # Validate
        validate_cleaned_data(df_clean)
        
        # Save
        save_cleaned_data(df_clean)
        
        print("\n=== Preprocessing Complete ===")
        print(f"✓ {len(df_clean)} parts ready for embedding generation")
        
    except Exception as e:
        print(f"✗ Error during preprocessing: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
