from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

from studybuddy.rag import rag_chain


console = Console()


# -----------------------------------
# DAY 11 RAG TEST QUESTIONS
# -----------------------------------

answerable_questions = [
    "What is a Python dictionary?",
    "What are the common dictionary operations?",
    "What is the difference between lists and tuples?",
    "What are the common operations performed on sets?",
    "What are the characteristics of Python lists?"
]

unanswerable_questions = [
    "What is a transformer architecture in deep learning?",
    "Who invented the Python programming language?"
]


# -----------------------------------
# TEST FUNCTION
# -----------------------------------

def test_question(question, expected_answerable):

    console.print(
        Panel(
            question,
            title="Student Question",
            border_style="cyan"
        )
    )

    try:
        result = rag_chain.invoke(question)

        answer = result["answer"]
        sources = result["sources"]

        console.print(
            Panel(
                answer,
                title="StudyBuddy Answer",
                border_style="green"
            )
        )

        # Display actual retrieved sources
        source_table = Table(
            title="Retrieved Sources",
            box=box.ROUNDED,
            show_lines=True
        )

        source_table.add_column("File", style="cyan")
        source_table.add_column("Page", style="yellow")

        for source in sources:
            source_table.add_row(
                str(source["file"]),
                str(source["page"])
            )

        if sources:
            console.print(source_table)
        else:
            console.print(
                "[red]No source documents retrieved.[/red]"
            )

        # Check expected behavior
        unknown = "i don't know from these notes" in answer.lower()

        if expected_answerable:
            passed = bool(sources) and not unknown
        else:
            passed = unknown

        if passed:
            console.print("[bold green]TEST: PASSED[/bold green]")
        else:
            console.print("[bold red]TEST: NEEDS REVIEW[/bold red]")

        return passed

    except Exception as error:

        console.print(
            Panel(
                str(error),
                title="Error",
                border_style="red"
            )
        )

        return False


# -----------------------------------
# RUN ALL TESTS
# -----------------------------------

console.print(
    Panel(
        "[bold cyan]STUDYBUDDY v0.2[/bold cyan]\n"
        "[white]DAY 11 - RAG CHATBOT TEST[/white]\n"
        "[green]Retrieval | Augmentation | Generation[/green]",
        border_style="blue",
        box=box.DOUBLE
    )
)

passed = 0
total = 0

console.print(
    "\n[bold yellow]PART 1: ANSWERABLE QUESTIONS[/bold yellow]"
)

for question in answerable_questions:

    total += 1

    if test_question(question, expected_answerable=True):
        passed += 1


console.print(
    "\n[bold yellow]PART 2: UNANSWERABLE QUESTIONS[/bold yellow]"
)

for question in unanswerable_questions:

    total += 1

    if test_question(question, expected_answerable=False):
        passed += 1


# -----------------------------------
# FINAL SUMMARY
# -----------------------------------

summary = Table(
    title="DAY 11 TEST SUMMARY",
    box=box.DOUBLE
)

summary.add_column("Metric", style="cyan")
summary.add_column("Result", style="green")

summary.add_row("Total questions", str(total))
summary.add_row("Passed tests", str(passed))
summary.add_row("Failed tests", str(total - passed))

console.print(summary)

if passed == total:
    console.print(
        Panel(
            "[bold green]ALL TESTS PASSED![/bold green]\n"
            "RAG chatbot passed all seven checks.",
            border_style="green"
        )
    )
else:
    console.print(
        Panel(
            "[bold yellow]Some tests need improvement.[/bold yellow]\n"
            "Review the answers and retrieved sources before proceeding.",
            border_style="yellow"
        )
    )