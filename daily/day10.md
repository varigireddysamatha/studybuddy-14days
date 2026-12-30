# Day 10: Vector Stores and Retrievers

## What I Learned
- Vector stores save document embeddings for semantic search.
- ChromaDB stores and retrieves vector embeddings.
- Retrievers fetch relevant document chunks based on a query.
- The `k` parameter controls the number of retrieved chunks.
- MMR (Maximal Marginal Relevance) balances relevance and diversity.

## Implementation
- Created a persistent ChromaDB vector database.
- Stored 13 document chunks.
- Used HuggingFace sentence-transformer embeddings.
- Implemented similarity search and MMR retrieval.
- Displayed source filenames and page numbers.

## Five Test Questions

| Question | Retrieved result | Evaluation |
|---|---|---|
| What is a Python dictionary? | PDF page 5 | Relevant result found |
| What are common dictionary operations? | TXT methods section | Partially relevant |
| Difference between lists and tuples? | PDF page 7 | Partially relevant |
| Common set operations? | PDF page 4 | Relevant result found |
| Characteristics of Python lists? | PDF page 1 | Relevant result found |

## Retrieval Comparison

- Similarity search with k=2 returned two chunks.
- Similarity search with k=6 returned more chunks, including some irrelevant content.
- MMR with k=2 returned diverse results.
- Increasing k does not always improve retrieval quality.

## Observation
ChromaDB successfully retrieved relevant information for several questions. However, some queries returned incomplete or unrelated chunks. This shows that retrieval quality depends on document chunking, query wording, and retrieval settings.

## Conclusion
I learned how to create a persistent vector database, store embeddings, and retrieve relevant document chunks using similarity search and MMR.