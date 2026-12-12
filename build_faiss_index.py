import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


load_dotenv()

PDF_FOLDER = "rag_files"
FAISS_INDEX_PATH = "faiss_index"

print("Loading PDFs from rag_files directory...")

documents = []

if not os.path.exists(PDF_FOLDER):
    os.makedirs(PDF_FOLDER)
    print(
        f"Created folder '{PDF_FOLDER}'. "
        "Please add your reference PDFs into this folder and re-run."
    )

else:
    for filename in os.listdir(PDF_FOLDER):
        if filename.endswith(".pdf"):
            filepath = os.path.join(PDF_FOLDER, filename)

            loader = PyPDFLoader(filepath)
            docs = loader.load()

            documents.extend(docs)

            print(f" Loaded: {filename} ({len(docs)} pages)")


if not documents:
    print(
        "No PDF documents found in 'rag_files/'. "
        "Add your PDF guides and run this script again."
    )

else:
    # Split documents into chunks for RAG retrieval
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    print(f"\nTotal document chunks created: {len(chunks)}")

    # Generate embeddings and build FAISS vector database
    print("\nCreating embeddings and saving FAISS index...")

    embeddings = OpenAIEmbeddings(
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    vectorstore.save_local(FAISS_INDEX_PATH)

    print(
        f"\nSuccess! FAISS index created and saved to: "
        f"'{FAISS_INDEX_PATH}/'"
    )