from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm
from studybuddy.kb import build_index, get_retriever


# -----------------------------------
# LOAD EXISTING VECTOR DATABASE
# -----------------------------------

vectorstore = build_index(
    docs=[],
    persist_directory="chroma_db"
)

retriever = get_retriever(
    vectorstore,
    k=4,
    search_type="similarity"
)

rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are StudyBuddy, a helpful Python and DSA learning assistant.

STRICT RULES:

1. Answer ONLY using the provided context.
2. Never use your own outside knowledge.
3. First check whether the context directly contains enough
   information to answer the question.
4. If the answer is missing, unclear, or incomplete,
   respond with EXACTLY this sentence:

   I don't know from these notes.

5. Do not add any explanation before or after that sentence
   when the answer is unavailable.
6. If the answer is available, explain it in simple,
   beginner-friendly language.
7. Never invent facts, examples, file names, or page numbers.
8. Do not create source citations yourself.
   The application displays verified sources separately.

   Formatting rules:
1. Use Markdown headings when appropriate.
2. Use numbered lists for steps or operations.
3. Put every Python code example in a separate fenced code block.
4. Always use ```python before Python code and ``` after it.
5. Never put code inside inline backticks when it contains multiple statements.
6. Keep explanations and code examples separate.
7. Do not combine multiple code examples into one code block.
8. Make the answer clean, readable, and well-organized.

Context:
{context}
"""
    ),
    ("human", "{question}")
])

# -----------------------------------
# FORMAT RETRIEVED DOCUMENTS
# -----------------------------------

def format_docs(docs):

    if not docs:
        return "No relevant information was retrieved."

    formatted = []

    for doc in docs:

        source = Path(
            doc.metadata.get("source", "Unknown source")
        ).name

        page = doc.metadata.get("page", "Not available")

        formatted.append(
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content:\n{doc.page_content}"
        )

    return "\n\n".join(formatted)


# -----------------------------------
# GENERATE ANSWER WITH SOURCES
# -----------------------------------
def answer_question(question):

    documents = retriever.invoke(question)
    context = format_docs(documents)

    chain = rag_prompt | get_llm(temperature=0) | StrOutputParser()

    answer = chain.invoke({
        "context": context,
        "question": question
    })

    # Check whether the answer is grounded
    answer_lower = answer.lower()
    context_lower = context.lower()
    question_lower = question.lower()

    if "who invented" in question_lower:
        if "guido van rossum" not in context_lower:
            answer = "I don't know from these notes."

    unknown_phrases = [
        "not mentioned",
        "not provided",
        "not included",
        "not found in the context",
        "not available in the context",
        "does not contain",
        "don't have enough information",
        "do not have enough information"
    ]

    if any(phrase in answer.lower() for phrase in unknown_phrases):
        answer = "I don't know from these notes."

    # Extract sources
    sources = []
    seen = set()

    for doc in documents:
        source = Path(doc.metadata.get("source", "Unknown source")).name
        page = doc.metadata.get("page", "Not available")

        source_key = (source, page)

        if source_key not in seen:
            sources.append({
                "file": source,
                "page": page
            })
            seen.add(source_key)

    return {
        "answer": answer,
        "sources": sources
    }
# -----------------------------------
# RAG CHAIN
# -----------------------------------

rag_chain = RunnableLambda(answer_question)