from llm import get_llm
from rich.console import Console
from rich.markdown import Markdown

console = Console()

QUESTION = "Explain Python loops with simple examples."

FORMAT_INSTRUCTIONS = """
You are an educational assistant.

Follow these rules:
1. Use professional and simple English.
2. Do not use emojis.
3. Do not use Markdown tables.
4. Keep the answer concise, around 150-200 words.
5. Use these headings:
   CONCEPT
   EXPLANATION
   SYNTAX
   EXAMPLE
   CODE EXPLANATION
   KEY TAKEAWAY
6. Include simple and correct Python examples.
7. Use Markdown code fences around code.
8. Do not omit any section.
"""

experiments = [
    (
        "PATIENT TEACHER",
        "Act as a patient teacher who explains concepts to beginners."
    ),
    (
        "STRICT EXAMINER",
        "Act as a professional examiner. Be formal and technically accurate."
    ),
    (
        "CRICKET FRIEND",
        "Explain using a simple cricket analogy while remaining professional."
    )
]


def display_response(title, response):
    console.rule(f"[bold blue]{title}[/bold blue]")

    content = response.content

    if isinstance(content, str) and content.strip():
        console.print(Markdown(content))
    else:
        console.print("[red]No response content was received.[/red]")
        console.print(f"Response metadata: {response.response_metadata}")


# System message experiment
for title, role in experiments:
    llm = get_llm(temperature=0.3)

    response = llm.invoke([
        ("system", role + "\n\n" + FORMAT_INSTRUCTIONS),
        ("human", QUESTION)
    ])

    display_response(title, response)


# Temperature experiment
console.rule("[bold green]TEMPERATURE COMPARISON[/bold green]")

for temperature in [0, 1]:
    llm = get_llm(temperature=temperature)

    response = llm.invoke([
        ("system", FORMAT_INSTRUCTIONS),
        ("human", QUESTION)
    ])

    display_response(f"TEMPERATURE {temperature}", response)