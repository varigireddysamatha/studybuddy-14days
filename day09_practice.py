from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all

console = Console()

console.print(
    Panel.fit(
        "[bold cyan]STUDYBUDDY[/bold cyan]\n"
        "[white]DAY 09 | DOCUMENT CHUNKING EXPERIMENT[/white]",
        border_style="cyan"
    )
)

console.print("\n[bold yellow]Loading documents...[/bold yellow]")

documents = load_all("data")

console.print(f"[green]✓[/green] Loaded [bold]{len(documents)}[/bold] documents.")

table = Table(
    title="Chunking Experiment Results",
    box=box.ROUNDED,
    border_style="cyan"
)

table.add_column("Chunk Size", justify="center")
table.add_column("Overlap", justify="center")
table.add_column("Total Chunks", justify="center")
table.add_column("Status", justify="center")

for size in [300, 1000, 2000]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    table.add_row(
        str(size),
        "200",
        str(len(chunks)),
        "[bold green]Success[/bold green]"
    )

    if size == 1000:
        selected_chunks = chunks

console.print()
console.print(table)

console.print(
    Panel(
        selected_chunks[0].page_content[:300],
        title="[bold green]First Chunk Preview[/bold green]",
        border_style="green"
    )
)

console.print(
    Panel.fit(
        "[bold green]✓ Chunking Experiment Completed Successfully![/bold green]",
        border_style="green"
    )
)