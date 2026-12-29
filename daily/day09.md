# Day 9 – Split Text and Turn It Into Embeddings

## 1. What I Learned

Today I learned how to prepare documents for a knowledge base using text splitting and embeddings.

### Text Splitting
- Documents are divided into smaller pieces called chunks.
- RecursiveCharacterTextSplitter splits text while trying to preserve meaningful boundaries.
- Chunk overlap helps retain context between consecutive chunks.

### Embeddings
- Embeddings convert text into numerical vectors.
- Similar meanings can have higher cosine similarity scores.
- I used the Hugging Face model `sentence-transformers/all-MiniLM-L6-v2`.
- The model generates 384-dimensional vectors.

## 2. Chunking Experiment

I tested three chunk sizes using 12 original documents.

| Chunk Size | Chunk Overlap | Total Chunks |
|---|---|---|
| 300 | 200 | 33 |
| 1000 | 200 | 13 |
| 2000 | 200 | 12 |

**Selected configuration:** 1000 characters with 200 overlap.

Reason: It provides a practical balance between preserving context and avoiding too many small chunks.

## 3. Embeddings Experiment

I converted six sentences into embedding vectors and calculated pairwise cosine similarity.

| Sentence Pair | Similarity |
|---|---:|
| Python language – Python development | 0.8147 |
| Python language – Learning Python | 0.7736 |
| Python development – Learning Python | 0.7004 |
| Python language – Cricket | 0.1994 |
| Python language – Weather | 0.0483 |
| Python development – Weather | 0.0206 |

### Observation
The highest similarity was 0.8147 between two Python-related sentences. The lowest was 0.0206 between Python development and cold weather.

This demonstrated that embeddings can represent semantic relationships between sentences.

## 4. Project Implementation

Created `studybuddy/kb.py` with two functions:

- `split_docs(docs)` – splits documents into smaller chunks.
- `get_embeddings()` – loads the Hugging Face embedding model.

## 5. Testing Results

- Loaded 12 documents successfully.
- Generated 13 chunks using the selected configuration.
- Loaded the embedding model successfully.
- Generated a 384-dimensional embedding vector.
- Tested both functions successfully using `test_kb.py`.

## 6. Key Takeaway

Text splitting prepares documents for efficient retrieval, while embeddings represent their meaning numerically. These are important building blocks for creating a Retrieval-Augmented Generation (RAG) system.