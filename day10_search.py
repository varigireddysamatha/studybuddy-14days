from rich.console import Console
from rich.panel import Panel
from studybuddy.kb import build_index, get_retriever

console = Console()

# Load the existing ChromaDB
vectorstore = build_index(docs=[], persist_directory="chroma_db")

# Five test questions
questions = [
    "What is a Python dictionary?",
    "What are the common dictionary operations?",
    "What is the difference between lists and tuples?",
    "What are the common operations performed on sets?",
    "What are the characteristics of Python lists?"
]

console.print(Panel(
    "STUDYBUDDY - DAY 10\nTesting Five Questions",
    style="bold blue"
))

# Create a retriever
retriever = get_retriever(
    vectorstore,
    k=2,
    search_type="similarity"
)

# Retrieve answers for all five questions
for number, question in enumerate(questions, start=1):

    console.print(
        Panel(question, title=f"Question {number}", style="bold yellow")
    )

    results = retriever.invoke(question)

    for i, doc in enumerate(results, start=1):

        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "Not available")

        console.print(
            Panel(
                f"{doc.page_content[:700]}\n\n"
                f"Source: {source}\n"
                f"Page: {page}",
                title=f"Retrieved Result {i}"
            )
        )
        