# NexusPart Project - Git Workflow Guide

## Initial Setup

```bash
# Initialize repository (already done)
git init

# Add all files
git add .

# Initial commit
git commit -m "Initial commit: Complete NexusPart RAG system"

# Add remote (replace with your GitHub repo URL)
git remote add origin https://github.com/yourusername/nexuspart.git

# Push to GitHub
git push -u origin main
```

## Development Workflow

### Feature Development

```bash
# Create feature branch
git checkout -b feature/your-feature-name

# Make changes
# ... edit files ...

# Stage changes
git add .

# Commit with descriptive message
git commit -m "feat: Add new feature description"

# Push feature branch
git push origin feature/your-feature-name

# Merge to main when ready
git checkout main
git merge feature/your-feature-name
git push origin main
```

### Commit Message Convention

Use conventional commits format:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `refactor:` Code refactoring
- `test:` Adding tests
- `chore:` Maintenance tasks

Examples:
```bash
git commit -m "feat: Add streaming response support to LLM client"
git commit -m "fix: Resolve FAISS index loading issue"
git commit -m "docs: Update README with GPU setup instructions"
git commit -m "refactor: Improve prompt template structure"
```

## Project Milestones (for commits)

### Phase 1: Foundation
```bash
git commit -m "chore: Initialize project structure and dependencies"
git commit -m "feat: Add configuration management system"
```

### Phase 2: Data Pipeline
```bash
git commit -m "feat: Implement data download from Google Drive"
git commit -m "feat: Add exploratory data analysis module"
git commit -m "feat: Create data preprocessing pipeline"
```

### Phase 3: Embeddings & Vector Store
```bash
git commit -m "feat: Implement embedding generation with Sentence Transformers"
git commit -m "feat: Build FAISS vector store with cosine similarity"
```

### Phase 4: RAG System
```bash
git commit -m "feat: Create semantic retriever module"
git commit -m "feat: Implement Ollama LLM client"
git commit -m "feat: Design prompt engineering templates"
git commit -m "feat: Build end-to-end RAG pipeline"
```

### Phase 5: User Interface
```bash
git commit -m "feat: Create Streamlit dashboard with interactive UI"
git commit -m "feat: Add similarity visualization charts"
git commit -m "feat: Implement performance metrics display"
```

### Phase 6: Documentation & Polish
```bash
git commit -m "docs: Add comprehensive README and setup guide"
git commit -m "docs: Create quick start guide"
git commit -m "chore: Add utility scripts for setup automation"
```

## Best Practices

1. **Commit Often**: Small, focused commits are better than large ones
2. **Write Clear Messages**: Explain what and why, not just what
3. **Test Before Commit**: Ensure code works before committing
4. **Keep Main Stable**: Only merge working code to main branch
5. **Use Branches**: Develop features in separate branches

## Viewing History

```bash
# View commit history
git log --oneline --graph --all

# View changes in a file
git log -p filename

# View who changed what
git blame filename
```

## Useful Commands

```bash
# Check status
git status

# View differences
git diff

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Discard local changes
git checkout -- filename

# Update from remote
git pull origin main

# Create and switch to new branch
git checkout -b branch-name

# List all branches
git branch -a

# Delete branch
git branch -d branch-name
```

## GitHub Integration

### Create Repository on GitHub

1. Go to GitHub.com
2. Click "New Repository"
3. Name it "nexuspart" or similar
4. Don't initialize with README (we already have one)
5. Copy the remote URL

### Push to GitHub

```bash
# Add remote
git remote add origin https://github.com/yourusername/nexuspart.git

# Push main branch
git push -u origin main

# Push all branches
git push --all origin
```

### Recommended .gitignore (already included)

The project includes a comprehensive `.gitignore` that excludes:
- Python cache files
- Virtual environments
- Data files (large CSVs)
- Model files
- Embeddings and indices
- Logs and temporary files

## Collaboration Workflow

If working with a team:

```bash
# Before starting work
git pull origin main

# Create feature branch
git checkout -b feature/my-feature

# Make changes and commit
git add .
git commit -m "feat: My feature"

# Push feature branch
git push origin feature/my-feature

# Create Pull Request on GitHub
# After review and approval, merge via GitHub UI
```

## Tags for Releases

```bash
# Create annotated tag
git tag -a v1.0.0 -m "Release version 1.0.0 - Complete RAG system"

# Push tags
git push origin --tags

# List tags
git tag -l
```

## Example Complete Workflow

```bash
# Day 1: Setup
git add .
git commit -m "chore: Initialize NexusPart project structure"
git commit -m "feat: Add data pipeline and preprocessing"
git push origin main

# Day 2: Embeddings
git checkout -b feature/embeddings
git add embeddings/
git commit -m "feat: Implement embedding generation and FAISS index"
git push origin feature/embeddings
git checkout main
git merge feature/embeddings
git push origin main

# Day 3: RAG Pipeline
git checkout -b feature/rag-pipeline
git add rag/
git commit -m "feat: Build complete RAG pipeline with Ollama"
git push origin feature/rag-pipeline
git checkout main
git merge feature/rag-pipeline
git push origin main

# Day 4: UI
git checkout -b feature/streamlit-ui
git add app.py
git commit -m "feat: Create interactive Streamlit dashboard"
git push origin feature/streamlit-ui
git checkout main
git merge feature/streamlit-ui
git push origin main

# Final: Documentation
git add README.md QUICKSTART.md
git commit -m "docs: Add comprehensive documentation"
git tag -a v1.0.0 -m "Release v1.0.0"
git push origin main --tags
```
