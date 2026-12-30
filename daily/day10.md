# Day 10: Vector Stores and Retrievers

## What I Learned
- Vector stores save document embeddings for semantic search.
- ChromaDB stores and retrieves vector embeddings.
- Retrievers fetch relevant document chunks based on a query.
- The `k` parameter controls the number of retrieved chunks.
- MMR (Maximal Marginal Relevance) balances relevance and diversity.

## Implementation
- Created a persistent ChromaDB vector database.
- Stored 14 document chunks.
- Used HuggingFace sentence-transformer embeddings.
- Implemented similarity search and MMR retrieval.
- Displayed source filenames and page numbers.

## Five Test Questions

| Question | Retrieved result | Evaluation |
|---|---|---|
| What is a Python dictionary? | TXT dictionary definition and methods section | Relevant result found |
| What are common dictionary operations? | PDF page 6 | Relevant result found |
| Difference between lists and tuples? | PDF page 7, explaining tuples | Partially relevant |
| Common set operations? | PDF page 4 | Relevant result found |
| Characteristics of Python lists? | TXT Python lists section | Relevant result found |

At least four questions returned useful relevant passages. The lists-versus-tuples question needs better retrieval because the returned passage mainly explained tuples.

## Retrieval Comparison

- Similarity search with k=2 returned two chunks.
- Similarity search with k=6 returned six chunks, including some irrelevant content.
- MMR with k=2 returned diverse results.
- Increasing k does not always improve retrieval quality.

## Retriever Comparison Experiment

I tested three retrieval configurations using the same question.

**Question:** What are the different ways to create a dictionary in Python?

### 1. Similarity Search – k=2
- Retrieved 2 chunks.
- Retrieved a dictionary explanation from PDF page 5.
- Also returned a broader Python notes chunk.

### 2. Similarity Search – k=6
- Retrieved 6 chunks.
- Included dictionary creation and common dictionary operations.
- Also returned unrelated content about tuples.

### 3. MMR Search – k=2
- Retrieved 2 chunks.
- Returned a Python notes chunk and a string-related PDF chunk.
- Demonstrated diversity, but the second result was not relevant to the dictionary question.

### Comparison Conclusion

Similarity search with k=2 provided the most focused results for this particular query. Increasing k returned more information but also introduced irrelevant chunks. MMR provided diverse results, but diversity did not always improve relevance.

This experiment helped me understand how the number of retrieved chunks and retrieval strategy affect search results.

## Observation

ChromaDB successfully retrieved relevant information for several questions. However, some queries returned incomplete or unrelated chunks. This shows that retrieval quality depends on document chunking, query wording, and retrieval settings.

## Conclusion

I learned how to create a persistent vector database, store embeddings, and retrieve relevant document chunks using similarity search and MMR.