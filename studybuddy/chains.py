from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.rule import Rule

console = Console()

llm = get_llm()


# STEP 1: EXPLAIN CHAIN

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a friendly and patient learning assistant. "
        "Explain the given educational topic to a {level} learner. "
        "Use simple language and a suitable example. "
        "Keep the explanation under 150 words. "
        "If the topic is not educational or you are unsure, "
        "clearly communicate that."
    ),
    ("human", "Explain the topic: {topic}")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# STEP 2: STUDY CHAIN

revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful study assistant. "
        "Create exactly 3 accurate, short and useful revision points "
        "based only on the given explanation."
    ),
    ("human", "Create 3 revision points from this explanation:\n\n{text}")
])

study_chain = (
    explain_chain
    | RunnableLambda(lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


# MAIN PROGRAM

if __name__ == "__main__":

    # WELCOME SCREEN

    console.print(
        Panel(
            "[bold cyan]STUDYBUDDY[/bold cyan]\n"
            "[white]Your AI Learning Assistant[/white]\n\n"
            "Learn concepts easily and prepare for revision!",
            border_style="cyan",
            padding=(1, 3)
        )
    )

    # INSTRUCTIONS

    console.print(
        Panel(
            "[bold green]What can you learn?[/bold green]\n\n"
            "• Python Programming\n"
            "• Data Structures and Algorithms\n"
            "• Machine Learning\n"
            "• Artificial Intelligence\n"
            "• Computer Science Concepts\n\n"
            "[bold yellow]Example topics:[/bold yellow]\n"
            "Python Functions, Binary Search, Linked Lists,\n"
            "Linear Regression, Artificial Intelligence",
            title="Getting Started",
            border_style="blue"
        )
    )

    # USER INPUT

    console.print(Rule("[bold green]START LEARNING[/bold green]"))

    topic = console.input(
        "\n[bold yellow]Enter the topic you want to learn: [/bold yellow]"
    ).strip()

    if not topic:
        console.print("[bold red]Please enter a topic![/bold red]")
        raise SystemExit

    # LEVEL SELECTION

    console.print(
        Panel(
            "1. School\n"
            "2. College\n"
            "3. Professional",
            title="[bold cyan]Choose Your Learning Level[/bold cyan]",
            border_style="blue"
        )
    )

    level_options = {
        "1": "school",
        "2": "college",
        "3": "professional"
    }

    choice = console.input(
        "[bold yellow]Enter your choice (1/2/3): [/bold yellow]"
    ).strip()

    if choice not in level_options:
        console.print("[bold red]Invalid choice! Please select 1, 2 or 3.[/bold red]")
        raise SystemExit

    level = level_options[choice]

    # EXPLANATION

    console.print(Rule("[bold green]GENERATING EXPLANATION[/bold green]"))

    with console.status("[bold cyan]StudyBuddy is preparing your explanation..."):
        explanation = explain_chain.invoke({
            "topic": topic,
            "level": level
        })

    console.print(
        Panel(
            Markdown(explanation),
            title=f"[bold green]{topic} - {level.capitalize()} Level[/bold green]",
            border_style="green",
            padding=(1, 2)
        )
    )

    # BATCH PROCESSING

    console.print(Rule("[bold green]REVISION PRACTICE - BATCH PROCESSING[/bold green]"))

    topics = [
        {"level": "college", "topic": "Python Functions"},
        {"level": "college", "topic": "Python Lists"},
        {"level": "college", "topic": "Python Dictionaries"}
    ]

    with console.status("[bold cyan]Generating revision points..."):
        results = study_chain.batch(topics)

    for item, result in zip(topics, results):

        console.print(
            Panel(
                Markdown(result),
                title=f"[bold cyan]{item['topic']} - Revision Points[/bold cyan]",
                border_style="blue",
                padding=(1, 2)
            )
        )

    # COMPLETION

    console.print(
        Panel(
            "[bold green]Learning session completed successfully![/bold green]\n"
            "Keep learning and revising with StudyBuddy!",
            border_style="green"
        )
    )