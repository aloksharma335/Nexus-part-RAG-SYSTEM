"""
Exploratory Data Analysis for Parts Dataset
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))
from config import RAW_DATA_PATH, LOGS_DIR

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def load_data():
    """Load the raw dataset"""
    print("=== Loading Dataset ===")
    # CSV uses semicolon delimiter and may have inconsistent fields
    df = pd.read_csv(
        RAW_DATA_PATH,
        delimiter=';',
        on_bad_lines='warn',  # Warn but continue on bad lines
        encoding='utf-8',
        low_memory=False
    )
    print(f"✓ Loaded {len(df)} rows and {len(df.columns)} columns")
    return df

def basic_statistics(df):
    """Display basic dataset statistics"""
    print("\n=== Basic Statistics ===")
    print(f"Shape: {df.shape}")
    print(f"\nColumn Names:\n{df.columns.tolist()}")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nFirst 5 rows:\n{df.head()}")
    print(f"\nDataset Info:")
    df.info()

def missing_value_analysis(df):
    """Analyze missing values"""
    print("\n=== Missing Value Analysis ===")
    missing = df.isnull().sum()
    missing_pct = (missing / len(df)) * 100
    
    missing_df = pd.DataFrame({
        'Column': missing.index,
        'Missing_Count': missing.values,
        'Missing_Percentage': missing_pct.values
    })
    missing_df = missing_df[missing_df['Missing_Count'] > 0].sort_values('Missing_Count', ascending=False)
    
    if len(missing_df) > 0:
        print(missing_df.to_string(index=False))
    else:
        print("✓ No missing values found!")
    
    return missing_df

def text_analysis(df):
    """Analyze text columns"""
    print("\n=== Text Analysis ===")
    
    # Identify text columns
    text_columns = df.select_dtypes(include=['object']).columns.tolist()
    print(f"Text columns: {text_columns}")
    
    for col in text_columns:
        print(f"\n--- {col} ---")
        
        # Remove NaN values for analysis
        valid_text = df[col].dropna()
        
        if len(valid_text) > 0:
            # Text length statistics
            text_lengths = valid_text.astype(str).str.len()
            print(f"Length stats:")
            print(f"  Min: {text_lengths.min()}")
            print(f"  Max: {text_lengths.max()}")
            print(f"  Mean: {text_lengths.mean():.2f}")
            print(f"  Median: {text_lengths.median():.2f}")
            
            # Unique values
            print(f"Unique values: {valid_text.nunique()}")
            
            # Sample values
            print(f"Sample values:")
            for val in valid_text.head(3):
                print(f"  - {val[:100]}...")  # First 100 chars
        else:
            print("  No valid text data")

def duplicate_analysis(df):
    """Analyze duplicate records"""
    print("\n=== Duplicate Analysis ===")
    
    # Full duplicates
    full_dupes = df.duplicated().sum()
    print(f"Full duplicate rows: {full_dupes} ({full_dupes/len(df)*100:.2f}%)")
    
    # Check each column for duplicates
    for col in df.columns:
        dupes = df[col].duplicated().sum()
        if dupes > 0:
            print(f"{col}: {dupes} duplicates ({dupes/len(df)*100:.2f}%)")

def visualize_distributions(df):
    """Create visualizations for key distributions"""
    print("\n=== Creating Visualizations ===")
    
    # Text length distribution for text columns
    text_columns = df.select_dtypes(include=['object']).columns.tolist()
    
    if text_columns:
        fig, axes = plt.subplots(len(text_columns), 1, figsize=(12, 4*len(text_columns)))
        if len(text_columns) == 1:
            axes = [axes]
        
        for idx, col in enumerate(text_columns):
            valid_text = df[col].dropna().astype(str)
            text_lengths = valid_text.str.len()
            
            axes[idx].hist(text_lengths, bins=50, edgecolor='black', alpha=0.7)
            axes[idx].set_title(f'Text Length Distribution: {col}')
            axes[idx].set_xlabel('Character Count')
            axes[idx].set_ylabel('Frequency')
            axes[idx].axvline(text_lengths.mean(), color='red', linestyle='--', label=f'Mean: {text_lengths.mean():.0f}')
            axes[idx].legend()
        
        plt.tight_layout()
        viz_path = LOGS_DIR / "eda_text_distributions.png"
        plt.savefig(viz_path, dpi=150, bbox_inches='tight')
        print(f"✓ Saved visualization to {viz_path}")
        plt.close()

def generate_report(df):
    """Generate comprehensive EDA report"""
    report_path = LOGS_DIR / "eda_report.txt"
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=== NexusPart EDA Report ===\n\n")
        f.write(f"Dataset Shape: {df.shape}\n")
        f.write(f"Columns: {df.columns.tolist()}\n\n")
        
        f.write("=== Summary Statistics ===\n")
        f.write(df.describe(include='all').to_string())
        f.write("\n\n")
        
        f.write("=== Missing Values ===\n")
        missing = df.isnull().sum()
        f.write(missing.to_string())
        f.write("\n\n")
        
        f.write("=== Data Types ===\n")
        f.write(df.dtypes.to_string())
        
    print(f"\n✓ Full report saved to {report_path}")

def main():
    """Run complete EDA pipeline"""
    try:
        # Load data
        df = load_data()
        
        # Run analyses
        basic_statistics(df)
        missing_value_analysis(df)
        text_analysis(df)
        duplicate_analysis(df)
        visualize_distributions(df)
        generate_report(df)
        
        print("\n=== EDA Complete ===")
        print(f"✓ Dataset has {len(df)} parts")
        print(f"✓ Ready for preprocessing")
        
    except Exception as e:
        print(f"✗ Error during EDA: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
