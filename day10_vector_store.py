from rich.console import Console
from rich.panel import Panel
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, build_index

console = Console()

console.print(Panel(
    "STUDYBUDDY - DAY 10\nVector Store Creation",
    style="bold blue"
))

# Step 1: Load documents
console.print("\n[bold yellow]1. Loading documents...[/bold yellow]")
documents = load_all("data")
console.print(f"Loaded documents: {len(documents)}")

# Step 2: Split documents
console.print("\n[bold yellow]2. Splitting documents...[/bold yellow]")
chunks = split_docs(documents, chunk_size=1000, chunk_overlap=200)
console.print(f"Generated chunks: {len(chunks)}")

# Step 3: Build ChromaDB index
console.print("\n[bold yellow]3. Building vector database...[/bold yellow]")
vectorstore = build_index(chunks, persist_directory="chroma_db")

console.print(
    Panel(
        f"ChromaDB is ready!\nStored chunks: {vectorstore._collection.count()}",
        style="bold green"
    )
)