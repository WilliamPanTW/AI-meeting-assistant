import os
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_ollama import OllamaLLM

PERSIST_DIRECTORY = "./chroma_db"


# ------------------------------
# LOAD TXT FILE
# ------------------------------
def load_single_txt_file(txt_path: str):
    if not os.path.exists(txt_path):
        raise FileNotFoundError(f"File not found: {txt_path}")

    loader = TextLoader(txt_path, encoding="utf-8")
    docs = loader.load()
    return docs


# ------------------------------
# BUILD VECTORSTORE
# ------------------------------
def build_vectorstore(documents, persist_dir: str):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n", "\u200c", " "]
    )
    chunks = splitter.split_documents(documents)

    embeddings = OllamaEmbeddings(model="all-minilm:latest")

    vectordb = Chroma.from_documents(
        chunks,
        embeddings,
        persist_directory=persist_dir
    )

    return vectordb


# ------------------------------
# LOAD PERSISTED CHROMA
# ------------------------------
def get_autodesk_vectorstore() -> Chroma:

    embedder = OllamaEmbeddings(model="all-minilm:latest")

    if not os.path.exists(PERSIST_DIRECTORY):
        raise FileNotFoundError("Vectorstore directory missing.")

    return Chroma(
        persist_directory=PERSIST_DIRECTORY,
        embedding_function=embedder,
    )


# ------------------------------
# RAG QUERY FUNCTION
# ------------------------------
def query_rag(question: str, db: Chroma):
    results = db.similarity_search(question, k=1)

    print("\n--- Retrieved Chunks ---")
    if not results:
        print(" No chunks found. Your vector DB may be empty.\n")
    else:
        for i, r in enumerate(results):
            print(f"Chunk {i+1}:\n{r.page_content[:200]}\n")

    context = "\n\n".join([doc.page_content for doc in results])

    prompt = f"""
    Use following context as reference:

    {context}

    QUESTION: {question}

    ANSWER:
    """

    llm = OllamaLLM(model="llama3.2:3b")
    return llm.invoke(prompt)


# ------------------------------
# MAIN EXECUTION
# ------------------------------
if __name__ == "__main__":

    docs = load_single_txt_file("./worktips.txt")
    print(f"Loaded {len(docs)} documents")
    print("Preview:", docs[0].page_content[:200], "...")

    vectordb = build_vectorstore(docs, PERSIST_DIRECTORY)
    print("Vectorstore built and persisted.")
    # grab the collection 
    db = get_autodesk_vectorstore()
    print("Vectorstore loaded.")

    user_question = input("\nEnter your question: ")
    result = query_rag(user_question, db)

    print("\n--- Final Answer ---")
    print(result)
