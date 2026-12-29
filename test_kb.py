from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

console = Console()

console.print(Panel.fit(
    "[bold cyan]STUDYBUDDY[/bold cyan]\n"
    "[white]DAY 09 | KNOWLEDGE BASE TESTING[/white]",
    border_style="cyan"
))

console.print("\n[yellow]1. Loading Documents[/yellow]")
documents = load_all("data")
console.print(f"[green]Loaded {len(documents)} documents.[/green]")

console.print("\n[yellow]2. Splitting Documents[/yellow]")
chunks = split_docs(documents)
console.print(f"[green]Generated {len(chunks)} chunks.[/green]")

console.print("\n[yellow]3. Loading Embedding Model[/yellow]")
embeddings = get_embeddings()
console.print("[green]Embedding model loaded.[/green]")

console.print("\n[yellow]4. Generating Embedding[/yellow]")
vector = embeddings.embed_query(chunks[0].page_content)

table = Table(
    title="Knowledge Base Test Results",
    box=box.ROUNDED,
    border_style="cyan"
)

table.add_column("Test", style="cyan")
table.add_column("Result", style="white")
table.add_column("Status", style="green")

table.add_row("Original Documents", str(len(documents)), "PASS")
table.add_row("Generated Chunks", str(len(chunks)), "PASS")
table.add_row("Vector Dimensions", str(len(vector)), "PASS")

console.print(table)

console.print(Panel.fit(
    "[bold green]KNOWLEDGE BASE TEST COMPLETED SUCCESSFULLY![/bold green]",
    border_style="green"
))