
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.prompt import Prompt
from rich.text import Text
from rich.rule import Rule
from rich import box

console = Console()

llm = get_llm()

SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are StudyBuddy, a friendly AI learning assistant.

    Your responsibilities:
    1. Help students understand Python, DSA and computer science.
    2. Explain concepts using simple beginner-friendly language.
    3. Encourage students and be patient.
    4. Give clear examples when needed.
    5. Ask one check-your-understanding question
       at the end of educational explanations.
    6. Never invent information.
    7. If you do not know something, say so honestly.
    """
)

MAX_HISTORY_MESSAGES = 4


def chat(history, user_text, trim=True):

    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)

    history.append(reply)

    if trim:
        history = [history[0]] + history[-MAX_HISTORY_MESSAGES:]

    return reply.content, history


def display_welcome(trim):

    console.clear()

    console.print(
        Panel(
            Text.from_markup(
                "[bold cyan]STUDYBUDDY[/bold cyan]\n"
                "[white]Your Personal AI Learning Assistant[/white]\n\n"
                "[yellow]Python  |  DSA  |  Computer Science[/yellow]"
            ),
            border_style="bright_blue",
            box=box.DOUBLE,
            padding=(1, 4),
            expand=True
        )
    )

    mode = (
        "[green]FULL CONVERSATION HISTORY[/green]"
        if not trim
        else "[yellow]TRIMMED HISTORY - LAST 4 MESSAGES[/yellow]"
    )

    console.print(
        Panel(
            f"[bold]Memory Mode:[/bold] {mode}\n"
            "[dim]Type 'exit' or 'quit' to end the conversation.[/dim]",
            title="[bold cyan]CHAT SETTINGS[/bold cyan]",
            border_style="blue",
            box=box.ROUNDED
        )
    )


def run_chat(trim=True):

    history = [SYSTEM_MESSAGE]

    display_welcome(trim)

    while True:

        console.print()

        user_text = Prompt.ask(
            "[bold green]You[/bold green]"
        ).strip()

        if user_text.lower() in {"exit", "quit"}:

            console.print(
                Panel(
                    "[bold cyan]Keep learning and growing! 🚀[/bold cyan]\n"
                    "[white]Thank you for using StudyBuddy.[/white]",
                    title="SESSION ENDED",
                    border_style="bright_blue",
                    box=box.ROUNDED
                )
            )
            break

        if not user_text:
            console.print("[yellow]Please enter a message.[/yellow]")
            continue

        console.print(
            Panel(
                user_text,
                title="[bold green]YOUR MESSAGE[/bold green]",
                border_style="green",
                box=box.ROUNDED
            )
        )

        try:

            with console.status(
                "[bold cyan]StudyBuddy is thinking...[/bold cyan]",
                spinner="dots"
            ):

                reply, history = chat(
                    history,
                    user_text,
                    trim=trim
                )

            console.print(
                Panel(
                    Markdown(reply),
                    title="[bold cyan]STUDYBUDDY 🤖[/bold cyan]",
                    border_style="bright_blue",
                    box=box.ROUNDED,
                    padding=(1, 2)
                )
            )

        except Exception as error:

            console.print(
                Panel(
                    f"[red]{error}[/red]",
                    title="[bold red]ERROR[/bold red]",
                    border_style="red"
                )
            )


if __name__ == "__main__":

    console.clear()

    console.print(
        Rule("[bold cyan]WELCOME TO STUDYBUDDY[/bold cyan]")
    )

    console.print("\n[bold yellow]Choose Chat Mode[/bold yellow]\n")

    console.print("[green]1.[/green] Full Conversation History")
    console.print("[yellow]2.[/yellow] Trimmed History (Last 4 Messages)")

    choice = Prompt.ask(
        "\n[bold cyan]Enter your choice[/bold cyan]",
        choices=["1", "2"]
    )

    if choice == "1":
        run_chat(trim=False)

    else:
        run_chat(trim=True)