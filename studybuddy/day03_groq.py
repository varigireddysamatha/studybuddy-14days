import time
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from langchain_groq import ChatGroq

load_dotenv()

console = Console()

models = {
    "GPT-OSS 120B": "openai/gpt-oss-120b",
    "GPT-OSS 20B": "openai/gpt-oss-20b"
}

console.print("\n[bold cyan]STUDYBUDDY - GROQ MODEL EXPERIMENT[/bold cyan]")
console.print("[yellow]Provider: Groq | Execution: Cloud[/yellow]\n")

for model_name, model_id in models.items():

    console.rule(f"[bold blue]{model_name}[/bold blue]")

    llm = ChatGroq(
        model=model_id,
        temperature=0.3,
        max_tokens=1000
    )

    count = 1

    while True:

        console.print(f"\n[bold blue]Experiment {count}[/bold blue]")

        prompt = console.input(
            "[bold cyan]Enter your prompt (type 'exit' to change model): [/bold cyan]"
        )

        if prompt.lower().strip() == "exit":
            break

        if not prompt.strip():
            console.print("[red]Please enter a valid prompt.[/red]")
            continue

        try:
            start_time = time.time()
            response = llm.invoke(prompt)
            response_time = time.time() - start_time

            console.print(
                Panel(
                    Markdown(response.content),
                    title=f"{model_name} Response",
                    border_style="green"
                )
            )

            console.print(
                f"[bold yellow]Response Time:[/bold yellow] "
                f"{response_time:.2f} seconds"
            )

        except Exception as error:
            console.print(f"[bold red]Error: {error}[/bold red]")

        count += 1

console.print("\n[bold green]Groq Experiments Completed![/bold green]")