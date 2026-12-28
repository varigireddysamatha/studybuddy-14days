import re
import time
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    WebBaseLoader
)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.table import Table
from rich import box


# ==========================================
# INITIAL SETUP
# ==========================================

console = Console()
llm = get_llm()


# ==========================================
# FUNCTION TO CLEAN DOCUMENT TEXT
# ==========================================

def clean_text(text):

    unwanted_words = ["Theme", "Auto", "Light", "Dark"]

    lines = text.splitlines()
    cleaned_lines = []

    for line in lines:
        line = line.strip()

        if line and line not in unwanted_words:
            cleaned_lines.append(line)

    cleaned_text = "\n".join(cleaned_lines)
    cleaned_text = re.sub(r"\n{2,}", "\n", cleaned_text)
    cleaned_text = re.sub(r"[ \t]+", " ", cleaned_text)

    return cleaned_text.strip()


# ==========================================
# PROJECT HEADER
# ==========================================

console.print(
    Panel(
        "[bold cyan]STUDYBUDDY – DOCUMENT ANALYSIS[/bold cyan]\n"
        "[white]Day 8: Load Documents and Summarise Them[/white]",
        border_style="cyan",
        box=box.DOUBLE,
        padding=(1, 2)
    )
)


# ==========================================
# 1. PDF LOADING
# ==========================================

console.print("\n[bold cyan]1. PDF DOCUMENT LOADING[/bold cyan]")

pdf_path = Path("data/python_data_structures.pdf")

if not pdf_path.exists():
    console.print("[bold red]PDF file not found![/bold red]")
    raise FileNotFoundError(pdf_path)

pdf_loader = PyPDFLoader(str(pdf_path))
pdf_docs = pdf_loader.load()

console.print(
    Panel(
        f"[bold green]Total PDF pages loaded: {len(pdf_docs)}[/bold green]",
        title="PDF Loading Status",
        border_style="green"
    )
)

if pdf_docs:

    console.print(
        Panel(
            str(pdf_docs[0].metadata),
            title="PDF Metadata",
            border_style="blue"
        )
    )

    pdf_preview = clean_text(pdf_docs[0].page_content)

    console.print(
        Panel(
            pdf_preview[:500],
            title="PDF Content Preview",
            border_style="blue"
        )
    )


# ==========================================
# 2. TEXT FILE LOADING
# ==========================================

console.print("\n[bold cyan]2. TEXT FILE LOADING[/bold cyan]")

text_path = Path("data/python_notes.txt")

if not text_path.exists():
    console.print("[bold red]Text file not found![/bold red]")
    raise FileNotFoundError(text_path)

text_loader = TextLoader(
    str(text_path),
    encoding="utf-8"
)

text_docs = text_loader.load()

console.print(
    Panel(
        f"[bold green]Total text documents loaded: {len(text_docs)}[/bold green]",
        title="Text Loading Status",
        border_style="green"
    )
)

if text_docs:

    console.print(
        Panel(
            str(text_docs[0].metadata),
            title="Text Metadata",
            border_style="blue"
        )
    )

    text_preview = clean_text(text_docs[0].page_content)

    console.print(
        Panel(
            text_preview[:500],
            title="Text Content Preview",
            border_style="blue"
        )
    )


# ==========================================
# 3. WEBPAGE LOADING
# ==========================================

console.print("\n[bold cyan]3. WEBPAGE LOADING[/bold cyan]")

web_url = "https://docs.python.org/3/tutorial/datastructures.html"

web_loader = WebBaseLoader(web_url)
web_docs = web_loader.load()

console.print(
    Panel(
        f"[bold green]Total webpage documents loaded: {len(web_docs)}[/bold green]",
        title="Webpage Loading Status",
        border_style="green"
    )
)

web_text = ""

if web_docs:

    console.print(
        Panel(
            str(web_docs[0].metadata),
            title="Webpage Metadata",
            border_style="blue"
        )
    )

    web_text = clean_text(web_docs[0].page_content)

    console.print(
        Panel(
            web_text[:500],
            title="Webpage Content Preview",
            border_style="blue"
        )
    )


# ==========================================
# DOCUMENT LOADING REPORT
# ==========================================

table = Table(
    title="DOCUMENT LOADING REPORT",
    box=box.ROUNDED,
    border_style="cyan"
)

table.add_column("Document Type", style="cyan")
table.add_column("Documents Loaded", justify="center", style="green")
table.add_column("Status", justify="center")

table.add_row(
    "PDF",
    str(len(pdf_docs)),
    "Success" if pdf_docs else "No documents"
)

table.add_row(
    "Text File",
    str(len(text_docs)),
    "Success" if text_docs else "No documents"
)

table.add_row(
    "Webpage",
    str(len(web_docs)),
    "Success" if web_docs else "No documents"
)

console.print(table)


# ==========================================
# 4. STUFF SUMMARISATION
# ==========================================

console.print(
    Panel(
        "[bold cyan]STUFF SUMMARISATION[/bold cyan]\n"
        "[white]Combining the complete webpage content into one prompt[/white]",
        border_style="cyan",
        box=box.DOUBLE,
        padding=(1, 2)
    )
)


# Create Stuff prompt

stuff_prompt = ChatPromptTemplate.from_template("""
You are StudyBuddy, a helpful Python learning assistant.

Summarise the following Python documentation.

Organise your answer using these sections:

1. Introduction
2. Important Concepts
3. Key Points
4. Simple Examples
5. Quick Revision

Use simple English and clear explanations.
Include only information supported by the document.
Avoid adding incorrect information.

Documentation:
{text}
""")


# Create Stuff chain

stuff_chain = (
    stuff_prompt
    | llm
    | StrOutputParser()
)


if web_text:

    # Limit input size

    webpage_text = web_text[:8000]

    start_time = time.perf_counter()

    try:

        with console.status(
            "[bold green]StudyBuddy is analysing the webpage...[/bold green]",
            spinner="dots"
        ):

            stuff_summary = stuff_chain.invoke({
                "text": webpage_text
            })

        execution_time = time.perf_counter() - start_time

        console.print(
            Panel(
                Markdown(stuff_summary),
                title="[bold green]PYTHON DOCUMENTATION SUMMARY[/bold green]",
                border_style="green",
                padding=(1, 2)
            )
        )

        # Performance report

        performance_table = Table(
            title="STUFF SUMMARISATION PERFORMANCE",
            box=box.ROUNDED,
            border_style="cyan"
        )

        performance_table.add_column("Metric", style="cyan")
        performance_table.add_column("Result", style="green")

        performance_table.add_row(
            "Method",
            "Stuff Summarisation"
        )

        performance_table.add_row(
            "Input Characters",
            str(len(webpage_text))
        )

        performance_table.add_row(
            "Execution Time",
            f"{execution_time:.2f} seconds"
        )

        console.print(performance_table)

    except Exception as error:

        console.print(
            f"[bold red]Stuff summarisation failed: {error}[/bold red]"
        )

else:

    console.print(
        "[bold yellow]Webpage content is empty. Stuff summarisation skipped.[/bold yellow]"
    )


# ==========================================
# 5. MAP-REDUCE SUMMARISATION
# ==========================================

console.print(
    Panel(
        "[bold cyan]MAP-REDUCE SUMMARISATION[/bold cyan]\n"
        "[white]Summarising PDF pages in smaller groups[/white]",
        border_style="cyan",
        box=box.DOUBLE,
        padding=(1, 2)
    )
)


# ------------------------------------------
# MAP PHASE
# ------------------------------------------

map_prompt = ChatPromptTemplate.from_template("""
You are StudyBuddy, a Python learning assistant.

Summarise this PDF page in a maximum of 60 words.

Include only:
- Main concept
- Important points
- One useful example, if available

Use simple English.
Do not add information that is not in the page.

Document:
{text}
""")

map_chain = (
    map_prompt
    | llm
    | StrOutputParser()
)


# ------------------------------------------
# REDUCE PHASE - GROUP SUMMARIES
# ------------------------------------------

group_reduce_prompt = ChatPromptTemplate.from_template("""
You are StudyBuddy, a Python learning assistant.

Combine these short page summaries into one concise summary.

Include:
1. Main concepts
2. Important points
3. Useful examples

Use simple English.
Remove repeated information.
Keep the answer within 100 words.

Page summaries:
{text}
""")

group_reduce_chain = (
    group_reduce_prompt
    | llm
    | StrOutputParser()
)


# ------------------------------------------
# FINAL REDUCE PHASE
# ------------------------------------------

final_reduce_prompt = ChatPromptTemplate.from_template("""
You are StudyBuddy, a Python learning assistant.

Create one final study guide using these group summaries.

Organise the answer into:

1. Introduction
2. Important Concepts
3. Key Points
4. Examples
5. Quick Revision

Use simple English.
Avoid repetition.
Include only information supported by the summaries.

Group summaries:
{text}
""")

final_reduce_chain = (
    final_reduce_prompt
    | llm
    | StrOutputParser()
)


# ------------------------------------------
# MAP-REDUCE EXECUTION
# ------------------------------------------

start_time = time.perf_counter()

page_summaries = []

try:

    # MAP: Summarise every PDF page

    with console.status(
        "[bold green]MAP: Analysing PDF pages...[/bold green]",
        spinner="dots"
    ):

        for index, doc in enumerate(pdf_docs):

            page_text = clean_text(doc.page_content)

            if page_text:

                # Limit each page input to avoid large prompts

                page_text = page_text[:5000]

                page_summary = map_chain.invoke({
                    "text": page_text
                })

                page_summaries.append(page_summary)


    console.print(
        Panel(
            f"[bold green]PDF pages processed: {len(pdf_docs)}[/bold green]\n"
            f"[bold green]Page summaries generated: {len(page_summaries)}[/bold green]",
            title="MAP PHASE COMPLETED",
            border_style="green"
        )
    )


    # GROUP REDUCE:
    # Combine only 3 page summaries at a time.

    group_summaries = []

    group_size = 3

    with console.status(
        "[bold yellow]REDUCE: Combining summaries in small groups...[/bold yellow]",
        spinner="dots"
    ):

        for index in range(0, len(page_summaries), group_size):

            summary_group = page_summaries[
                index:index + group_size
            ]

            combined_text = "\n\n".join(summary_group)

            group_summary = group_reduce_chain.invoke({
                "text": combined_text
            })

            group_summaries.append(group_summary)


    console.print(
        Panel(
            f"[bold green]Individual page summaries: {len(page_summaries)}[/bold green]\n"
            f"[bold green]Group summaries generated: {len(group_summaries)}[/bold green]",
            title="GROUP REDUCE COMPLETED",
            border_style="green"
        )
    )


    # FINAL REDUCE:
    # Combine the smaller group summaries.

    with console.status(
        "[bold yellow]FINAL REDUCE: Preparing the complete study guide...[/bold yellow]",
        spinner="dots"
    ):

        final_summary = final_reduce_chain.invoke({
            "text": "\n\n".join(group_summaries)
        })


    execution_time = time.perf_counter() - start_time


    # Display final PDF summary

    console.print(
        Panel(
            Markdown(final_summary),
            title="[bold green]FINAL PDF STUDY GUIDE[/bold green]",
            border_style="green",
            padding=(1, 2)
        )
    )


    # --------------------------------------
    # MAP-REDUCE PERFORMANCE REPORT
    # --------------------------------------

    performance_table = Table(
        title="MAP-REDUCE PERFORMANCE",
        box=box.ROUNDED,
        border_style="cyan"
    )

    performance_table.add_column("Metric", style="cyan")
    performance_table.add_column("Result", style="green")

    performance_table.add_row(
        "Method",
        "Hierarchical Map-Reduce"
    )

    performance_table.add_row(
        "PDF Pages Processed",
        str(len(pdf_docs))
    )

    performance_table.add_row(
        "Page Summaries",
        str(len(page_summaries))
    )

    performance_table.add_row(
        "Group Summaries",
        str(len(group_summaries))
    )

    performance_table.add_row(
        "Group Size",
        str(group_size)
    )

    performance_table.add_row(
        "Execution Time",
        f"{execution_time:.2f} seconds"
    )

    console.print(performance_table)


    console.print(
        Panel(
            "[bold green]Map-Reduce summarisation completed successfully![/bold green]",
            border_style="green"
        )
    )


except Exception as error:

    console.print(
        Panel(
            f"[bold red]Map-Reduce summarisation failed[/bold red]\n\n{error}",
            title="Error",
            border_style="red"
        )
    )


# ==========================================
# FINAL COMPLETION MESSAGE
# ==========================================

console.print(
    Panel(
        "[bold cyan]DAY 8 – DOCUMENT ANALYSIS COMPLETED[/bold cyan]\n"
        "[white]PDF, text file and webpage loading were tested.[/white]\n"
        "[white]Stuff and hierarchical Map-Reduce summarisation were attempted.[/white]",
        border_style="cyan",
        box=box.DOUBLE,
        padding=(1, 2)
    )
)