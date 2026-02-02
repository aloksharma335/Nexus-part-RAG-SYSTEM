# ⚠️ IMPORTANT: Setup Required Before Using the App

## Current Status

✅ **Code is complete** - All files created
✅ **Dependencies installed** - Python packages ready
❌ **Data not ready** - Need to download and process
❌ **Embeddings not created** - Need to generate
❌ **Vector database not built** - Need to create
❌ **Ollama not setup** - Need to install

## Why the App Shows Errors

The Streamlit app tries to load:
1. Cleaned data from `data/processed/Parts_cleaned.csv` - **NOT FOUND**
2. Embeddings from `embeddings/embeddings.npy` - **NOT FOUND**
3. FAISS index from `embeddings/faiss_index/` - **NOT FOUND**
4. Ollama server at `http://localhost:11434` - **NOT RUNNING**

## 🚀 Quick Fix - Run Setup Now!

### Option 1: Automated Setup (Recommended)

```bash
# This will do everything automatically
python scripts/setup_complete.py
```

This takes 15-20 minutes and will:
- ✅ Download dataset from Google Drive
- ✅ Run exploratory data analysis
- ✅ Clean and preprocess data
- ✅ Generate embeddings
- ✅ Build FAISS vector database

### Option 2: Manual Step-by-Step

```bash
# Step 1: Download data (2-3 minutes)
python data/download_data.py

# Step 2: Analyze data (1 minute)
python data/eda.py

# Step 3: Clean data (1-2 minutes)
python data/preprocessing.py

# Step 4: Generate embeddings (5-10 minutes)
python embeddings/generate_embeddings.py

# Step 5: Build vector database (1 minute)
python embeddings/vector_store.py
```

## 🤖 Setup Ollama (Required for LLM)

### Windows:
1. Download from: https://ollama.ai/download
2. Install Ollama
3. Run setup script:
```bash
python scripts/setup_ollama.py
```

### Mac/Linux:
```bash
# Install Ollama
curl https://ollama.ai/install.sh | sh

# Or on Mac
brew install ollama

# Start server
ollama serve

# Pull model
ollama pull llama3
```

## ✅ After Setup is Complete

Once all steps are done, restart the app:

```bash
streamlit run app.py
```

Or use the safe launcher:

```bash
python start_app.py
```

## 🔍 Check What's Ready

Run this to see what's done and what's missing:

```bash
python scripts/verify_installation.py
```

## ⏱️ Time Estimate

- **Automated setup**: 15-20 minutes
- **Ollama setup**: 10 minutes
- **Total**: ~30 minutes

Then you'll have a fully working RAG system! 🎉

## 📝 Current Next Step

**RUN THIS NOW:**
```bash
python scripts/setup_complete.py
```

This will get your data ready. While it runs, you can install Ollama in parallel.
