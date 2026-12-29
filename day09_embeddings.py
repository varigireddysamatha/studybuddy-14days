import numpy as np
from itertools import combinations

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

from langchain_huggingface import HuggingFaceEmbeddings

console = Console()

console.print(
    Panel.fit(
        "[bold cyan]STUDYBUDDY[/bold cyan]\n"
        "[white]DAY 09 | TEXT EMBEDDINGS & SIMILARITY ANALYSIS[/white]",
        border_style="cyan"
    )
)

sentences = [
    "Python is a popular programming language.",
    "Python is used for software development and automation.",
    "Programming in Python is easy to learn.",
    "Cricket is a popular sport played around the world.",
    "The weather is very cold during winter.",
    "Pizza is a popular food in many countries."
]

console.print("\n[yellow]Loading Hugging Face embedding model...[/yellow]")

with console.status("[bold cyan]Generating embeddings..."):
    embeddings_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectors = embeddings_model.embed_documents(sentences)

console.print("[bold green]✓ Embeddings generated successfully![/bold green]")
console.print(f"[cyan]Total sentences:[/cyan] {len(sentences)}")
console.print(f"[cyan]Vector dimensions:[/cyan] {len(vectors[0])}")

table = Table(
    title="Pairwise Cosine Similarity Results",
    box=box.ROUNDED,
    border_style="cyan"
)

table.add_column("Sentence 1", style="white", width=35)
table.add_column("Sentence 2", style="white", width=35)
table.add_column("Similarity", justify="center")
table.add_column("Relationship", justify="center")

def cosine_similarity(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

for i, j in combinations(range(len(sentences)), 2):
    score = cosine_similarity(vectors[i], vectors[j])

    if score >= 0.6:
        relationship = "[bold green]Related[/bold green]"
    elif score >= 0.3:
        relationship = "[yellow]Moderate[/yellow]"
    else:
        relationship = "[red]Less Related[/red]"

    table.add_row(
        sentences[i],
        sentences[j],
        f"{score:.4f}",
        relationship
    )

console.print()
console.print(table)

console.print(
    Panel.fit(
        "[bold green]✓ Embedding Experiment Completed Successfully![/bold green]\n"
        "[white]All 15 sentence pairs analyzed.[/white]",
        border_style="green"
    )
)