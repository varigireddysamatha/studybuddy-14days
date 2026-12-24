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


# STEP 1: Explain Chain

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# STEP 2: Study Chain

revision_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | RunnableLambda(lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


# MAIN PROGRAM

if __name__ == "__main__":

    console.print(
        Panel(
            "[bold cyan]STUDYBUDDY - AI LEARNING ASSISTANT[/bold cyan]\n"
            "[white]Day 4: Prompt Templates and Chains[/white]",
            border_style="cyan"
        )
    )

    # EXPLAIN CHAIN

    console.print(Rule("[bold green]EXPLAIN CHAIN[/bold green]"))

    explanation = explain_chain.invoke({
        "level": "school",
        "topic": "Python Loops"
    })

    console.print(
        Panel(
            Markdown(explanation),
            title="[bold yellow]Python Loops - School Level[/bold yellow]",
            border_style="green",
            padding=(1, 2)
        )
    )

    # STUDY CHAIN WITH BATCH

    console.print(Rule("[bold green]STUDY CHAIN - BATCH PROCESSING[/bold green]"))

    topics = [
        {"level": "college", "topic": "Python Functions"},
        {"level": "college", "topic": "Python Lists"},
        {"level": "college", "topic": "Python Dictionaries"}
    ]

    results = study_chain.batch(topics)

    for topic, result in zip(topics, results):

        console.print(
            Panel(
                Markdown(result),
                title=f"[bold cyan]{topic['topic']} - Revision Points[/bold cyan]",
                border_style="blue",
                padding=(1, 2)
            )
        )

    console.print(
        Panel(
            "[bold green]Day 4 Chain Execution Completed Successfully![/bold green]",
            border_style="green"
        )
    )