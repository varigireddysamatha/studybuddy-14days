from rich.console import Console
from rich.panel import Panel

from studybuddy.kb import build_index, get_retriever

console = Console()

# Load existing vector database
vectorstore = build_index(
    docs=[],
    persist_directory="chroma_db"
)

question = "What are the different ways to create a dictionary in Python?"

console.print(
    Panel(
        "STUDYBUDDY - DAY 10\nRetriever Comparison",
        style="bold blue"
    )
)

# Compare Similarity k=2
console.print("\n[bold yellow]1. Similarity Search - k=2[/bold yellow]")

retriever_2 = get_retriever(
    vectorstore,
    k=2,
    search_type="similarity"
)

results_2 = retriever_2.invoke(question)

for i, doc in enumerate(results_2, start=1):
    console.print(
        Panel(
            f"{doc.page_content[:600]}\n\n"
            f"Source: {doc.metadata.get('source', 'Unknown')}\n"
            f"Page: {doc.metadata.get('page', 'Not available')}",
            title=f"Result {i}"
        )
    )

# Compare Similarity k=6
console.print("\n[bold yellow]2. Similarity Search - k=6[/bold yellow]")

retriever_6 = get_retriever(
    vectorstore,
    k=6,
    search_type="similarity"
)

results_6 = retriever_6.invoke(question)

for i, doc in enumerate(results_6, start=1):
    console.print(
        Panel(
            f"{doc.page_content[:600]}\n\n"
            f"Source: {doc.metadata.get('source', 'Unknown')}\n"
            f"Page: {doc.metadata.get('page', 'Not available')}",
            title=f"Result {i}"
        )
    )

# Compare MMR k=2
console.print("\n[bold yellow]3. MMR Search - k=2[/bold yellow]")

retriever_mmr = get_retriever(
    vectorstore,
    k=2,
    search_type="mmr"
)

results_mmr = retriever_mmr.invoke(question)

for i, doc in enumerate(results_mmr, start=1):
    console.print(
        Panel(
            f"{doc.page_content[:600]}\n\n"
            f"Source: {doc.metadata.get('source', 'Unknown')}\n"
            f"Page: {doc.metadata.get('page', 'Not available')}",
            title=f"Result {i}"
        )
    )

console.print(
    Panel("Retriever comparison completed!", style="bold green")
)