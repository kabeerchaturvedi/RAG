from pathlib import Path

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

pdf_path = Path(__file__).parent.parent / "data" / "sample.pdf"


# PDF Loader
loader = PyPDFLoader(str(pdf_path))
docs = loader.load()


# Split the document into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = text_splitter.split_documents(docs)

# Embedding the chunks using OpenAI Embeddings
emedding_model = OpenAIEmbeddings(model="text-embedding-3-large")

# Vector Store
vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=emedding_model,
    collection_name="sample_collection",
    url="http://localhost:6333",
)

print("Vector store created and documents embedded successfully.")
