from studybuddy.chains import make_flashcards, make_quiz

from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule

console = Console()


def show_topics():

    console.print(
        Panel(
            "[bold cyan]PYTHON PROGRAMMING[/bold cyan]\n"
            "1. Python Basics\n"
            "2. Python Loops\n"
            "3. Python Functions\n"
            "4. Python Lists\n"
            "5. Python Dictionaries\n"
            "6. Object-Oriented Programming\n\n"

            "[bold green]DATA STRUCTURES AND ALGORITHMS[/bold green]\n"
            "7. Arrays\n"
            "8. Linked Lists\n"
            "9. Stacks and Queues\n"
            "10. Searching Algorithms\n"
            "11. Sorting Algorithms\n"
            "12. Trees\n\n"

            "[bold yellow]OTHER TECHNICAL TOPICS[/bold yellow]\n"
            "13. Machine Learning\n"
            "14. Artificial Intelligence\n"
            "15. DBMS\n"
            "16. Operating Systems\n\n"

            "[bold white]You can also enter any other technical topic.[/bold white]",
            title="Choose Your Learning Topic",
            border_style="cyan",
            padding=(1, 2)
        )
    )


def display_flashcards(flashcards):

    console.print(Rule("[bold green]YOUR FLASHCARDS[/bold green]"))

    for number, card in enumerate(flashcards.cards, start=1):

        console.print(
            Panel(
                f"[bold yellow]Question:[/bold yellow]\n{card.question}\n\n"
                f"[bold green]Answer:[/bold green]\n{card.answer}",
                title=f"Flashcard {number}",
                border_style="blue",
                padding=(1, 2)
            )
        )


def run_quiz(quiz):

    console.print(Rule("[bold green]START YOUR QUIZ[/bold green]"))

    score = 0

    for number, question in enumerate(quiz.questions, start=1):

        console.print(
            Panel(
                f"[bold white]{question.question}[/bold white]",
                title=f"Question {number}",
                border_style="cyan"
            )
        )

        for index, option in enumerate(question.options, start=1):
            console.print(f"  [bold yellow]{index}.[/bold yellow] {option}")

        while True:

            user_choice = console.input(
                "\n[bold yellow]Enter your answer (1-4): [/bold yellow]"
            ).strip()

            if user_choice in ["1", "2", "3", "4"]:
                break

            console.print("[bold red]Please enter a number from 1 to 4.[/bold red]")

        selected_index = int(user_choice) - 1

        if selected_index == question.correct_index:

            score += 1

            console.print(
                "\n[bold green]Correct answer! Well done![/bold green]"
            )

        else:

            correct_option = question.options[question.correct_index]

            console.print(
                "\n[bold red]Incorrect answer![/bold red]"
            )

            console.print(
                f"[bold green]Correct answer: {correct_option}[/bold green]"
            )

        console.print(
            Panel(
                question.explanation,
                title="Explanation",
                border_style="blue"
            )
        )

    percentage = (score / len(quiz.questions)) * 100

    console.print(Rule("[bold green]QUIZ RESULT[/bold green]"))

    console.print(
        Panel(
            f"[bold cyan]Your Score: {score}/{len(quiz.questions)}[/bold cyan]\n\n"
            f"[bold yellow]Percentage: {percentage:.2f}%[/bold yellow]",
            title="Final Result",
            border_style="green",
            padding=(1, 3)
        )
    )

    if percentage == 100:
        console.print("[bold green]Excellent! Perfect score![/bold green]")

    elif percentage >= 60:
        console.print("[bold yellow]Good work! Keep practising![/bold yellow]")

    else:
        console.print("[bold red]Keep learning. You can improve with practice![/bold red]")


def main():

    console.print(
        Panel(
            "[bold cyan]STUDYBUDDY - DAY 5[/bold cyan]\n"
            "[white]Structured Output: Flashcards and Quizzes[/white]\n\n"
            "Learn, practise and test your knowledge!",
            border_style="cyan",
            padding=(1, 3)
        )
    )

    show_topics()

    topic = console.input(
        "\n[bold yellow]Enter a technical topic: [/bold yellow]"
    ).strip()

    if not topic:
        console.print("[bold red]Please enter a topic![/bold red]")
        return

    console.print(
        Panel(
            "1. Generate Flashcards\n"
            "2. Take Quiz\n"
            "3. Generate Flashcards and Take Quiz",
            title="Choose an Activity",
            border_style="blue"
        )
    )

    choice = console.input(
        "[bold yellow]Enter your choice (1/2/3): [/bold yellow]"
    ).strip()

    if choice not in ["1", "2", "3"]:
        console.print("[bold red]Invalid choice! Please select 1, 2 or 3.[/bold red]")
        return

    try:

        if choice in ["1", "3"]:

            console.print(
                Rule("[bold green]GENERATING FLASHCARDS[/bold green]")
            )

            with console.status("[bold cyan]StudyBuddy is creating flashcards..."):
                flashcards = make_flashcards(topic)

            display_flashcards(flashcards)

        if choice in ["2", "3"]:

            console.print(
                Rule("[bold green]GENERATING QUIZ[/bold green]")
            )

            with console.status("[bold cyan]StudyBuddy is preparing your quiz..."):
                quiz = make_quiz(topic)

            console.print(
                Rule("[bold green]GENERATED QUIZ[/bold green]")
            )

            run_quiz(quiz)

    except Exception as error:

        console.print(
            Panel(
                f"[bold red]Something went wrong:[/bold red]\n{error}\n\n"
                "Please check your connection and try again.",
                title="Error",
                border_style="red"
            )
        )

    finally:

        console.print(
            Panel(
                "[bold green]Thank you for using StudyBuddy![/bold green]\n"
                "Keep learning and keep growing!",
                border_style="green"
            )
        )


if __name__ == "__main__":
    main()