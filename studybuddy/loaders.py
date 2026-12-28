from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)


def load_all(folder="data"):
    """
    Load all PDF and TXT files from the given folder.
    Returns a list of LangChain Document objects.
    """

    documents = []

    folder_path = Path(folder)

    if not folder_path.exists():
        print("Data folder not found!")
        return documents

    # Load PDF files
    for pdf_file in folder_path.glob("*.pdf"):

        loader = PyPDFLoader(str(pdf_file))
        documents.extend(loader.load())

    # Load TXT files
    for text_file in folder_path.glob("*.txt"):

        loader = TextLoader(
            str(text_file),
            encoding="utf-8"
        )

        documents.extend(loader.load())

    return documents