from dotenv import load_dotenv
from fastapi import APIRouter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

# Must run before any OpenAI client is created so OPENAI_API_KEY is available.
load_dotenv()

router = APIRouter(
    prefix="/query",
    tags=["query"],
)

# Reads OPENAI_API_KEY from the environment (loaded from .env above).
openai_client = OpenAI()

# Embedding chunks
emedding_model = OpenAIEmbeddings(model="text-embedding-3-large")

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=emedding_model,
    collection_name="sample_collection",
    url="http://localhost:6333",
)


@router.post("/")
async def query(question: str):
    search_results = vector_db.similarity_search(query=question)
    print(f"Search results for question '{question}': {search_results}")

    context = " ".join(
        [
            f"[Page {result.metadata.get('page', '?')}] {result.page_content}"
            for result in search_results
        ]
    )

    SYSTEM_PROMPT = f"""
    You are a helpful assistant that answers questions based on the context provided.
    If the context does not contain the answer, respond with "I don't know."
    
    {context}
    """

    response = openai_client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
    )

    return {
        "question": question,
        "answer": response.choices[0].message.content,
    }
