import time
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from langchain_ollama import ChatOllama

console = Console()

llm = ChatOllama(
    model="llama3.2",
    temperature=0.3
)

console.print("\n[bold cyan]STUDYBUDDY - LOCAL LLM EXPERIMENT[/bold cyan]")
console.print("[yellow]Model: Llama 3.2 | Provider: Ollama[/yellow]\n")

console.print("[green]Enter your prompts one by one. Type 'exit' to stop.[/green]\n")

count = 1

while True:
    console.print(f"[bold blue]Experiment {count}[/bold blue]")

    prompt = console.input("[bold cyan]Enter your prompt: [/bold cyan]")

    if prompt.lower() == "exit":
        break

    if not prompt.strip():
        console.print("[red]Please enter a valid prompt.[/red]\n")
        continue

    start_time = time.time()
    response = llm.invoke(prompt)
    response_time = time.time() - start_time

    console.print(
        Panel(
            Markdown(response.content),
            title="Llama 3.2 Response",
            border_style="green"
        )
    )

    console.print(
        f"[bold yellow]Response Time:[/bold yellow] {response_time:.2f} seconds\n"
    )

    count += 1

console.print("[bold green]Experiment Completed![/bold green]")