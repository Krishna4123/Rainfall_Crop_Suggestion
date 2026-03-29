import os
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_PATH = os.path.join(BASE_DIR, "datasets", "rag_crop_documents.txt")
CHROMA_DB_DIR = os.path.join(BASE_DIR, "chroma_db")

def create_vector_db():
    print(f"[VECTOR DB] Loading unstructured crop documents from:\n   {DOCS_PATH}")
    
    if not os.path.exists(DOCS_PATH):
        raise FileNotFoundError(f"Could not find {DOCS_PATH}. Run extract_rag_text.py first if needed.")

    # Load the big text file
    loader = TextLoader(DOCS_PATH, encoding='utf-8')
    documents = loader.load()

    # Split by the separator defined in extract_rag_text.py
    text_splitter = CharacterTextSplitter(
        separator="\n--------------------------------------------------\n",
        chunk_size=1000, 
        chunk_overlap=0
    )
    docs = text_splitter.split_documents(documents)
    
    # Removing empty chunks just in case
    docs = [d for d in docs if d.page_content.strip()]
    
    print(f"[VECTOR DB] Generated {len(docs)} crop profiles/chunks.")
    
    print("[VECTOR DB] Initializing local HuggingFace embeddings (all-MiniLM-L6-v2)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    print(f"[VECTOR DB] Storing vectors in ChromaDB at {CHROMA_DB_DIR}. This may take a few minutes...")
    # Initialize Chroma, clearing old DB if it exists
    vectorstore = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=CHROMA_DB_DIR
    )
    
    print("[VECTOR DB] ✅ Vector Database successfully created and persisted!")

if __name__ == "__main__":
    create_vector_db()
