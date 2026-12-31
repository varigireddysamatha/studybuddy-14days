import streamlit as st
import time
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from studybuddy.llm import get_llm
from studybuddy.chains import (
    explain_chain,
    study_chain,
    make_flashcards,
    summarise_chain
)
from studybuddy.loaders import load_all
from studybuddy.rag import rag_chain

from rich.console import Console
from rich.panel import Panel
from rich import box


# ===================================
# RICH TERMINAL CONFIGURATION
# ===================================

console = Console()

console.print(
    Panel(
        "[bold cyan]STUDYBUDDY v0.2[/bold cyan]\n"
        "[white]AI-Powered Learning Assistant[/white]\n"
        "[green]Starting web application...[/green]",
        border_style="cyan",
        box=box.DOUBLE
    )
)


# ===================================
# STREAMLIT PAGE CONFIGURATION
# ===================================

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="🎓",
    layout="wide"
)


# ===================================
# CUSTOM CSS
# ===================================

st.markdown("""
<style>

.stApp {
    background-color: #f5f8fc;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #17365d;
}

.subtitle {
    font-size: 17px;
    color: #526579;
}

div.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    height: 45px;
}

</style>
""", unsafe_allow_html=True)


# ===================================
# LOAD LLM
# ===================================

llm = get_llm()


# ===================================
# STUDYBUDDY PERSONA
# ===================================

SYSTEM_MESSAGE = """
You are StudyBuddy, a friendly and patient AI learning assistant.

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


# ===================================
# SESSION STATE
# ===================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "generated_flashcards" not in st.session_state:
    st.session_state.generated_flashcards = None

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "revision_points" not in st.session_state:
    st.session_state.revision_points = None

if "document_summary" not in st.session_state:
    st.session_state.document_summary = None

if "loaded_document_count" not in st.session_state:
    st.session_state.loaded_document_count = 0


# ===================================
# CHAT FUNCTION
# ===================================

def get_chat_response(user_text):

    history = [SystemMessage(content=SYSTEM_MESSAGE)]

    for message in st.session_state.messages:

        if message["role"] == "user":
            history.append(
                HumanMessage(content=message["content"])
            )

        else:
            history.append(
                AIMessage(content=message["content"])
            )

    history.append(HumanMessage(content=user_text))

    with console.status("[bold cyan]StudyBuddy is thinking..."):

        response = llm.invoke(history)

    console.print(
        Panel(
            "[green]Chat response generated successfully![/green]",
            title="CHAT STATUS",
            border_style="green"
        )
    )

    return response.content


# ===================================
# DOCUMENT SUMMARISATION FUNCTION
# ===================================

def summarise_documents(uploaded_files):

    documents = []

    # Read uploaded files
    for uploaded_file in uploaded_files:

        file_name = uploaded_file.name
        file_extension = Path(file_name).suffix.lower()

        if file_extension == ".pdf":

            pdf_reader = PdfReader(
                BytesIO(uploaded_file.getvalue())
            )

            for page_number, page in enumerate(pdf_reader.pages):

                text = page.extract_text() or ""

                if text.strip():

                    documents.append(
                        Document(
                            page_content=text,
                            metadata={
                                "source": file_name,
                                "page": page_number + 1
                            }
                        )
                    )

        elif file_extension == ".txt":

            text = uploaded_file.getvalue().decode("utf-8")

            if text.strip():

                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": file_name
                        }
                    )
                )

    if not documents:
        return None

    # Group five pages/documents together
    groups = [
        documents[i:i + 5]
        for i in range(0, len(documents), 5)
    ]

    group_summaries = []

    progress = st.progress(0)
    status = st.empty()

    total_groups = len(groups)

    # Retry when Groq rate limit is reached
    def generate_summary(text):

        for attempt in range(5):

            try:

                return summarise_chain.invoke({
                    "text": text
                })

            except Exception as error:

                error_message = str(error)

                if "429" in error_message or "rate_limit" in error_message:

                    wait_time = 5 * (attempt + 1)

                    status.warning(
                        f"Groq rate limit reached. "
                        f"Retrying in {wait_time} seconds..."
                    )

                    time.sleep(wait_time)

                else:
                    raise error

        raise Exception(
            "Groq rate limit persisted after multiple retries. "
            "Please try again later."
        )

    # Summarise each group
    for index, group in enumerate(groups, start=1):

        text_content = "\n\n".join(
            document.page_content
            for document in group
        )

        status.info(
            f"Summarising group {index} of {total_groups}..."
        )

        summary = generate_summary(text_content)

        group_summaries.append(summary)

        progress.progress(index / total_groups)

    # Generate final summary
    status.info("Preparing final combined summary...")

    final_summary = generate_summary(
        "\n\n".join(group_summaries)
    )

    progress.progress(1.0)

    status.success("Summary generated successfully!")

    console.print(
        Panel(
            f"[green]Files processed:[/green] {len(uploaded_files)}\n"
            f"[green]Pages/documents:[/green] {len(documents)}\n"
            f"[green]Groups summarised:[/green] {total_groups}",
            title="DOCUMENT SUMMARY STATUS",
            border_style="green"
        )
    )

    return final_summary, len(uploaded_files)


# ===================================
# SIDEBAR
# ===================================

with st.sidebar:

    st.title("🎓 StudyBuddy")

    st.caption("Your Personal AI Learning Assistant")

    st.divider()

    st.subheader("Choose Learning Mode")

    mode = st.radio(
        "Select a mode:",
        [
            "Chat",
            "Explain",
            "Flashcards",
            "Summarise My Notes",
            "Ask My Notes"
        ]
    )

    st.divider()

    st.markdown("### 📚 Learning Topics")

    st.markdown("""
    - Python Programming
    - Data Structures
    - Algorithms
    - Machine Learning
    - Artificial Intelligence
    """)

    st.divider()

    st.caption("StudyBuddy v0.2 | Built with Python & LangChain")


# ===================================
# MAIN HEADER
# ===================================

st.markdown(
    '<div class="main-title">🎓 StudyBuddy AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Learn smarter. Understand better. Prepare confidently.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ===================================
# MODE 1: CHAT
# ===================================

if mode == "Chat":

    st.subheader("💬 Chat with StudyBuddy")

    st.write(
        "Ask questions about Python, DSA, Machine Learning "
        "or any computer science topic."
    )

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Ask me anything you are studying...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("StudyBuddy is thinking..."):

                try:

                    reply = get_chat_response(prompt)

                    st.markdown(reply)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": reply
                    })

                except Exception as error:

                    st.error(f"Something went wrong: {error}")

                    console.print(
                        f"[bold red]Chat error: {error}[/bold red]"
                    )


# ===================================
# MODE 2: EXPLAIN
# ===================================

elif mode == "Explain":

    st.subheader("📘 Understand Any Topic")

    st.write(
        "Enter a topic and StudyBuddy will explain it "
        "using simple language and examples."
    )

    topic = st.text_input(
        "Enter your topic",
        placeholder="Example: Python Functions"
    )

    level = st.selectbox(
        "Choose your learning level",
        ["school", "college", "professional"]
    )

    if st.button("✨ Explain Topic", use_container_width=True):

        if not topic.strip():

            st.warning("Please enter a topic.")

        else:

            try:

                with st.spinner("Preparing your explanation..."):

                    explanation = explain_chain.invoke({
                        "topic": topic,
                        "level": level
                    })

                    revision = study_chain.invoke({
                        "topic": topic,
                        "level": level
                    })

                st.session_state.explanation = explanation
                st.session_state.revision_points = revision

                console.print(
                    Panel(
                        f"[green]Explanation generated for:[/green] {topic}",
                        title="EXPLAIN STATUS",
                        border_style="green"
                    )
                )

            except Exception as error:

                st.error(f"Error: {error}")

                console.print(
                    f"[bold red]Explain error: {error}[/bold red]"
                )

    if st.session_state.explanation:

        st.markdown("### 📖 Explanation")

        st.markdown(st.session_state.explanation)

        st.divider()

        st.markdown("### 📝 Three Revision Points")

        st.markdown(st.session_state.revision_points)


# ===================================
# MODE 3: FLASHCARDS
# ===================================

elif mode == "Flashcards":

    st.subheader("🗂️ Create Your Flashcards")

    st.write(
        "Generate five question-and-answer flashcards "
        "to revise your topics."
    )

    topic = st.text_input(
        "Enter a topic for flashcards",
        placeholder="Example: Python Lists"
    )

    if st.button("🚀 Generate Flashcards", use_container_width=True):

        if not topic.strip():

            st.warning("Please enter a topic.")

        else:

            try:

                with st.spinner("Creating your flashcards..."):

                    result = make_flashcards(topic)

                st.session_state.generated_flashcards = result

                console.print(
                    Panel(
                        f"[green]Five flashcards created for:[/green] {topic}",
                        title="FLASHCARD STATUS",
                        border_style="green"
                    )
                )

            except Exception as error:

                st.error(f"Error: {error}")

                console.print(
                    f"[bold red]Flashcard error: {error}[/bold red]"
                )

    if st.session_state.generated_flashcards:

        st.markdown("### 🎯 Your Flashcards")

        for index, card in enumerate(
            st.session_state.generated_flashcards.cards,
            start=1
        ):

            with st.expander(f"Flashcard {index}: {card.question}"):

                st.markdown("**Answer:**")

                st.success(card.answer)


# ===================================
# MODE 4: SUMMARISE MY NOTES
# ===================================

elif mode == "Summarise My Notes":

    st.subheader("📚 Summarise My Notes")

    st.write(
        "Upload your study materials and StudyBuddy "
        "will generate a simple, organised summary."
    )

    uploaded_files = st.file_uploader(
        "📂 Upload your study documents",
        type=["pdf", "txt"],
        accept_multiple_files=True,
        help="You can upload multiple PDF and TXT files."
    )

    if uploaded_files:

        st.success(
            f"{len(uploaded_files)} file(s) selected successfully!"
        )

        st.markdown("### 📄 Uploaded Documents")

        for file in uploaded_files:

            st.write(
                f"📘 {file.name} "
                f"({file.size / 1024:.2f} KB)"
            )

    if st.button(
        "✨ Summarise Documents",
        use_container_width=True
    ):

        if not uploaded_files:

            st.warning("Please upload at least one PDF or TXT file.")

        else:

            try:

                with st.spinner(
                    "StudyBuddy is reading your documents..."
                ):

                    result = summarise_documents(uploaded_files)

                if result:

                    summary, file_count = result

                    st.session_state.document_summary = summary
                    st.session_state.loaded_document_count = file_count

                else:

                    st.warning(
                        "No readable text was found in the uploaded files."
                    )

            except Exception as error:

                st.error(f"Summarisation failed: {error}")

                console.print(
                    f"[bold red]Summarisation error: {error}[/bold red]"
                )

    if st.session_state.document_summary:

        st.divider()

        st.success(
            f"{st.session_state.loaded_document_count} file(s) "
            "summarised successfully!"
        )

        st.markdown("### 📝 Your Study Notes Summary")

        st.markdown(
            st.session_state.document_summary
        )


# ===================================
# MODE 5: ASK MY NOTES (RAG)
# ===================================

elif mode == "Ask My Notes":

    st.subheader("📚 Ask My Notes")

    st.write(
        "Ask questions from your uploaded learning resources. "
        "StudyBuddy retrieves relevant information and answers "
        "using your notes."
    )

    st.info(
        "StudyBuddy uses your existing Python and DSA knowledge base. "
        "If the answer is not available in your notes, it will say so."
    )

    question = st.text_input(
        "Enter your question",
        placeholder="Example: What is a Python dictionary?"
    )

    if st.button(
        "🔍 Find Answer",
        use_container_width=True
    ):

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            try:

                with st.spinner(
                    "Searching your notes and preparing an answer..."
                ):

                    result = rag_chain.invoke(question)

                st.markdown("### 💡 StudyBuddy Answer")

                st.markdown(result["answer"])

                st.divider()

                if result["answer"].strip() == "I don't know from these notes.":

                    st.info(
                        "No relevant supporting information found in your notes."
                    )

                else:

                    st.markdown("### 📖 Retrieved Sources")

                    if result["sources"]:

                        with st.expander(
                            "View source documents and pages",
                            expanded=True
                        ):

                            for source in result["sources"]:

                                file_name = source["file"]
                                page = source["page"]

                                if isinstance(page, int):

                                    page_text = f"Page {page + 1}"

                                else:

                                    page_text = "Page not available"

                                st.markdown(
                                    f"📄 **{file_name}** — {page_text}"
                                )

                    else:

                        st.warning(
                            "No source documents were retrieved."
                        )

                console.print(
                    Panel(
                        "[green]RAG answer generated successfully![/green]",
                        title="ASK MY NOTES STATUS",
                        border_style="green"
                    )
                )

            except Exception as error:

                st.error(
                    f"Unable to answer your question: {error}"
                )

                console.print(
                    f"[bold red]RAG error: {error}[/bold red]"
                )


# ===================================
# FOOTER
# ===================================

st.divider()

st.markdown(
    "<center>Made with ❤️ using Python, LangChain and Streamlit</center>",
    unsafe_allow_html=True
)