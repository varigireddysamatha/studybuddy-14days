# Day 11: RAG Chatbot With Sources

## 1. Objective

Build a Retrieval-Augmented Generation (RAG) chatbot that answers questions using stored learning materials and displays the sources used to generate answers.

## 2. What I Learned

- Closed-book LLMs generate answers using their existing training knowledge.
- Open-book systems use external documents to find relevant information.
- RAG stands for Retrieval-Augmented Generation.
- Retrieval finds relevant information from documents.
- Augmentation adds retrieved information to the prompt.
- Generation produces an answer based on the retrieved context.
- Grounding helps prevent unsupported answers.
- Source attribution identifies the document and page used.

## 3. RAG Workflow

1. User enters a question.
2. Retriever searches the vector database.
3. Relevant document chunks are retrieved.
4. Retrieved content is added to the prompt.
5. LLM generates an answer using the supplied context.
6. StudyBuddy displays the answer and its sources.

If the information is unavailable in the notes, StudyBuddy responds:

"I don't know from these notes."

## 4. Implementation

Created:

- `studybuddy/rag.py`

Updated:

- `app.py`

The RAG implementation uses:

- LangChain
- Chroma Vector Store
- HuggingFace Embeddings
- Groq LLM
- Streamlit

The retriever uses similarity search with k=4.

The existing knowledge base uses chunk size 500 and chunk overlap 100.

## 5. Streamlit Integration

Added a new learning mode:

**Ask My Notes**

Features:
- Ask questions from stored learning resources.
- Retrieve relevant document chunks.
- Generate answers using retrieved context.
- Display source filenames and PDF page numbers.
- Display an unknown-answer message when information is unavailable.
- Hide irrelevant retrieved sources when the answer is unknown.

## 6. Testing

Tested seven questions:

### Answerable Questions
1. What is a Python dictionary?
2. What are the common dictionary operations?
3. What is the difference between lists and tuples?
4. What are the common operations performed on sets?
5. What are the characteristics of Python lists?

### Unanswerable Questions
6. What is a transformer architecture in deep learning?
7. Who invented the Python programming language?

### Test Results

- All 7 test cases passed.
- Answerable questions generated relevant responses.
- Source documents and page information were displayed.
- Unanswerable questions returned the required response.
- Unknown answers did not display irrelevant sources.

Also tested all five Streamlit learning modes successfully.

## 7. Key Learning

I learned how to connect a vector database, retriever and LLM to build a RAG-based question-answering system.

I also learned the importance of grounding answers in retrieved documents and displaying source information for transparency.

## 8. Outcome

Successfully integrated a RAG-based Ask My Notes feature into StudyBuddy.

StudyBuddy now supports five learning modes:

1. Chat
2. Explain
3. Flashcards
4. Summarise My Notes
5. Ask My Notes

**Project Version: StudyBuddy v0.2**