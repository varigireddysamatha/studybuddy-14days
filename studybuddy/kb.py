from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


def split_docs(docs, chunk_size=500, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(docs)
   

def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def build_index(docs, persist_directory="chroma_db"):
    embeddings = get_embeddings()

    vectorstore = Chroma(
        collection_name="studybuddy",
        embedding_function=embeddings,
        persist_directory=persist_directory
    )

    # Add documents only when the collection is empty
    if vectorstore._collection.count() == 0:
        if docs:
            vectorstore.add_documents(docs)
            print(f"Added {len(docs)} documents to ChromaDB.")
        else:
            print("No documents provided.")
    else:
        print("Existing vector database found. Skipping document insertion.")

    return vectorstore


def get_retriever(vectorstore, k=4, search_type="similarity"):
    if search_type == "mmr":
        return vectorstore.as_retriever(
            search_type="mmr",
            search_kwargs={"k": k, "fetch_k": 20}
        )

    return vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )
