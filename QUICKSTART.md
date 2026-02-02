# NexusPart Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.11+ installed
- 10GB free disk space
- Internet connection for downloads

### Option 1: Automated Setup (Recommended)

```bash
# 1. Navigate to project directory
cd Nexus

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Run automated setup
python scripts/setup_complete.py

# 5. Setup Ollama
python scripts/setup_ollama.py

# 6. Launch dashboard
streamlit run app.py
```

### Option 2: Manual Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download and prepare data
python data/download_data.py
python data/eda.py
python data/preprocessing.py

# 3. Generate embeddings
python embeddings/generate_embeddings.py
python embeddings/vector_store.py

# 4. Setup Ollama
python scripts/setup_ollama.py

# 5. Launch dashboard
streamlit run app.py
```

## 🎯 First Query

Once the dashboard is running:

1. Open browser to `http://localhost:8501`
2. Enter a query like: **"Need replacement for hydraulic pump"**
3. Click **"Search & Recommend"**
4. View results:
   - Similar parts with similarity scores
   - AI-generated recommendation
   - Performance metrics

## 📊 Example Queries

Try these queries to test the system:

- "Industrial bearing for high-temperature application"
- "Electric motor controller for 3-phase system"
- "Replacement for hydraulic pump HP-2000"
- "Valve assembly for high-pressure application"
- "Sensor for temperature monitoring"

## ⚡ Performance Tips

### For Faster Inference:

1. **Use GPU**: Install CUDA-enabled PyTorch
   ```bash
   pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
   ```

2. **Adjust Batch Size**: Edit `config.py`
   ```python
   BATCH_SIZE = 64  # Higher for GPU, lower for CPU
   ```

3. **Use Smaller Model**: In `config.py`
   ```python
   OLLAMA_MODEL = "phi3"  # Faster than llama3
   ```

## 🐛 Common Issues

### Issue: "Cannot connect to Ollama"
**Solution**: Start Ollama server
```bash
ollama serve
```

### Issue: "Dataset not found"
**Solution**: Run download script
```bash
python data/download_data.py
```

### Issue: "FAISS index not found"
**Solution**: Build vector store
```bash
python embeddings/generate_embeddings.py
python embeddings/vector_store.py
```

## 📚 Learn More

- Full documentation: See `README.md`
- Architecture details: See system architecture diagram in README
- Code structure: Explore the modular codebase

## 🎓 Understanding the System

### What happens when you search?

1. **Your Query** → Converted to embedding vector
2. **Semantic Search** → FAISS finds similar parts
3. **Context Building** → Top-K parts retrieved
4. **LLM Generation** → Ollama generates recommendation
5. **Display** → Results shown in dashboard

### Key Components:

- **Embeddings**: Convert text to numbers for similarity
- **FAISS**: Fast similarity search engine
- **Ollama**: Local LLM for recommendations
- **Streamlit**: Interactive web dashboard

## 🎯 Next Steps

1. ✅ Run the system with example queries
2. ✅ Explore the code structure
3. ✅ Try different embedding models
4. ✅ Experiment with prompt engineering
5. ✅ Add your own dataset

---

**Need Help?** Check the full README.md or open an issue on GitHub.
