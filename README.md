# 📝 CV ↔ Job Recommender

A lightweight, CPU-friendly pipeline that matches candidate CVs to job descriptions in milliseconds—no GPU required.

---

## 🌐 High-Level Pipeline

### 1. Ingestion  
- **What happens:**  
  - Load raw CVs and job offers in PDF, DOCX, TXT or JSONL format  
  - Extract plain text using **pdfplumber** and **python-docx**  
- **Why it matters:**  
  Uniform plain-text inputs enable reliable downstream NLP processing.

---

### 2. Pre-processing  
- **What happens:**  
  - Lower-case all text, strip accents and extra whitespace  
  - Lemmatize tokens with **spaCy** (e.g., “developing” → “develop”)  
  - Remove stop-words  
- **Why it matters:**  
  Consolidates variations (“developer” vs. “developed”) and drops noise for a smaller, cleaner vocabulary.

---

### 3. Embedding  
- **What happens:**  
  - Encode each document with **Sentence-Transformers MiniLM-L6-v2** into a 384-dimensional vector  
  - L2-normalize vectors so that cosine similarity becomes a simple dot product  
- **Why it matters:**  
  Captures full-document semantics in a dense vector space where similar texts cluster closely.

---

### 4. Indexing & Search  
- **What happens:**  
  - Build two approximate-nearest-neighbour indices (one for CVs, one for jobs) using **HNSWLib** on CPU (or **FAISS** on Linux/GPU)  
  - Execute k-NN queries in logarithmic time  
- **Why it matters:**  
  Delivers sub-10 ms retrieval even with 100 k+ documents—orders of magnitude faster than brute-force scanning.

---

### 5. Hybrid Re-ranking  
- **What happens for each ANN hit:**  
  1. **Skill overlap** via regex/NER (e.g., Python, AWS, React) → Jaccard ratio  
  2. **Experience match** by parsing years of experience (scaled 0–1)  
  3. **Embedding similarity** via cosine score  
  - Combine into a weighted sum:  
    ```text
    final_score = 0.60 × embedding + 0.30 × skill + 0.10 × experience
    ```  
- **Why it matters:**  
  Merges semantic matching with explicit skill and experience signals for more accurate rankings.

---
