from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm, get_summary_llm
from studybuddy.schemas import FlashcardSet, QuizSet

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.rule import Rule

console = Console()

llm = get_llm()


# ==========================================
# DAY 4: EXPLAIN CHAIN
# ==========================================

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


# ==========================================
# DAY 4: STUDY CHAIN
# ==========================================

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


# ==========================================
# DAY 5: FLASHCARD CHAIN
# ==========================================

flashcard_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an accurate educational flashcard generator. "
        "Create exactly five useful flashcards about the given topic. "
        "Use beginner-friendly questions and short answers. "
        "Every answer must be factually correct. "
        "Avoid misleading statements, repeated questions and vague answers. "
        "If the topic is outside computer science or education, "
        "still create accurate educational flashcards if possible."
    ),
    ("human", "Create five flashcards about: {topic}")
])

flashcard_maker = llm.with_structured_output(FlashcardSet)

flashcard_chain = flashcard_prompt | flashcard_maker


def make_flashcards(topic):

    result = flashcard_chain.invoke({
        "topic": topic
    })

    if len(result.cards) != 5:
        raise ValueError(
            "The flashcard generator must return exactly five cards."
        )

    return result


# ==========================================
# DAY 5: QUIZ CHAIN
# ==========================================

quiz_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an expert computer science teacher and quiz creator.

Create exactly THREE factually accurate multiple-choice questions
about the given educational topic.

STRICT RULES:

1. Each question must have exactly four options.
2. Options must be short terms or phrases, not full sentences.
3. All four options must be different.
4. Only ONE option must be clearly correct.
5. The correct_answer field must contain the exact text of one option.
6. Do not create ambiguous questions.
7. Avoid questions involving vague claims such as
   'most common', 'best', or 'primary' unless the answer is
   universally established and the question is specific.
8. Do not create questions where multiple options can be correct.
9. Include a short explanation for the correct answer.
10. Check the question, options and correct answer for factual accuracy
    before returning the result.

Return exactly three questions.
"""
    ),
    ("human", "Create a beginner-friendly quiz about: {topic}")
])

quiz_maker = llm.with_structured_output(QuizSet)

quiz_chain = quiz_prompt | quiz_maker


def make_quiz(topic):

    result = quiz_chain.invoke({
        "topic": topic
    })

    if len(result.questions) != 3:
        raise ValueError(
            "The quiz must contain exactly three questions."
        )

    for question in result.questions:

        if len(question.options) != 4:
            raise ValueError(
                "Each question must have four options."
            )

        if not 0 <= question.correct_index <= 3:
            raise ValueError(
                "Invalid correct answer index."
            )

    return result


# ==========================================
# DAY 8: DOCUMENT SUMMARISATION CHAIN
# ==========================================

summarise_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are StudyBuddy, a helpful document summarisation assistant.

Your task is to summarise the given study material.

Follow these rules:

1. Use simple and beginner-friendly English.
2. Include the important concepts.
3. Preserve important definitions.
4. Include useful examples from the document.
5. Do not add information that is not supported by the document.
6. Avoid unnecessary repetition.
7. Do not skip important topics.

Organise the summary using these headings:

1. Document Introduction
2. Important Concepts
3. Key Points
4. Examples
5. Quick Revision

Make the summary clear and useful for students.
"""
    ),
    (
        "human",
        "Summarise the following study material:\n\n{text}"
    )
])

# Use a faster Groq model specifically for summarisation
summary_llm = get_summary_llm()

summarise_chain = (
    summarise_prompt
    | summary_llm
    | StrOutputParser()
)


# ==========================================
# DAY 4: MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    console.print(
        Panel(
            "[bold cyan]STUDYBUDDY[/bold cyan]\n"
            "[white]Your AI Learning Assistant[/white]\n\n"
            "Learn concepts easily and prepare for revision!",
            border_style="cyan",
            padding=(1, 3)
        )
    )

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

    console.print(
        Rule("[bold green]START LEARNING[/bold green]")
    )

    topic = console.input(
        "\n[bold yellow]Enter the topic you want to learn: [/bold yellow]"
    ).strip()

    if not topic:
        console.print("[bold red]Please enter a topic![/bold red]")
        raise SystemExit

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
        console.print("[bold red]Invalid choice![/bold red]")
        raise SystemExit

    level = level_options[choice]

    console.print(
        Rule("[bold green]GENERATING EXPLANATION[/bold green]")
    )

    with console.status("[bold cyan]Preparing explanation..."):

        explanation = explain_chain.invoke({
            "topic": topic,
            "level": level
        })

    console.print(
        Panel(
            Markdown(explanation),
            title=f"{topic} - {level.capitalize()} Level",
            border_style="green"
        )
    )

    console.print(
        Rule("[bold green]REVISION PRACTICE - BATCH PROCESSING[/bold green]")
    )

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
                title=f"{item['topic']} - Revision Points",
                border_style="blue"
            )
        )

    console.print(
        Panel(
            "[bold green]Learning session completed successfully![/bold green]\n"
            "Keep learning and revising with StudyBuddy!",
            border_style="green"
        )
    )