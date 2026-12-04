# RAG

A small Retrieval-Augmented Generation (RAG) project. It loads a PDF, splits it into chunks, embeds the chunks with OpenAI, and stores them in a Qdrant vector database. A FastAPI service exposes a `/query` endpoint for asking questions.

> **Status:** indexing works. The `/query` endpoint currently returns a placeholder answer. Retrieval and answer generation are not implemented yet.

## Tech stack

Pinned versions come from [requirements.txt](requirements.txt).

| Purpose | Package | Version |
| --- | --- | --- |
| API framework | `fastapi` / `fastapi-cli` | 0.165.0 / 0.34 |
| ASGI server | `uvicorn` | 0.55.0 |
| RAG orchestration | `langchain` | 1.5.2 |
| LLM and embeddings | `langchain-openai` / `openai` | 1.8.5 / 3.62.2 |
| Vector store | `langchain-qdrant` / `qdrant-client` | 1.2.0 / 1.15.1 |
| PDF loading | `langchain-community` / `pypdf` | 0.4.2 / 7.2.0 |
| Text splitting | `langchain-text-splitters` | 1.2.0 |
| Agent graphs | `langgraph` | 1.2.25 |
| Config | `python-dotenv` | 1.2.4 |
| Validation | `pydantic` | 2.14.4 |
| Vector database (Docker) | `qdrant/qdrant` | latest |

Python 3.12 is used in development.

## Project structure

```
RAG/
├── app/
│   └── index.py          # Load PDF -> chunk -> embed -> store in Qdrant
├── routes/
│   └── query.py          # POST /query endpoint
├── data/
│   └── sample.pdf        # Document to index
├── main.py               # FastAPI application entry point
├── docker-compose.yml    # Qdrant vector database
├── requirements.txt
└── .env                  # Secrets (not committed)
```

## Prerequisites

- Python 3.12
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- An OpenAI API key with available credits

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/kabeerchaturvedi/RAG.git
   cd RAG
   ```

2. **Create a virtual environment and install dependencies**

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   On macOS or Linux, use `source venv/bin/activate`. Note that `requirements.txt` includes `pywin32`, which only installs on Windows. Remove that line on other platforms.

3. **Configure environment variables**

   Create a `.env` file in the project root:

   ```
   OPENAI_API_KEY=your-openai-api-key
   ```

4. **Start Qdrant**

   ```bash
   docker compose up -d
   ```

   Qdrant listens on `localhost:6333` (REST) and `localhost:6334` (gRPC).

## Usage

### Index the PDF

Run from the project root:

```bash
python -m app.index
```

This reads `data/sample.pdf`, splits it into 1000-character chunks with 200 overlap, embeds them with `text-embedding-3-large`, and stores them in the `sample_collection` collection in Qdrant.

### Run the API

```bash
fastapi dev main.py
```

Open http://127.0.0.1:8000/docs for the interactive API docs.

| Method | Path | Description |
| --- | --- | --- |
| POST | `/query/?question=...` | Ask a question (placeholder answer for now) |

## Troubleshooting

- **`Missing credentials` from OpenAI:** the variable must be named `OPENAI_API_KEY`, and `.env` must be in the project root.
- **`429 You have no credits remaining`:** add credits at https://platform.openai.com/settings/organization/billing/.
- **Qdrant connection errors:** check that the container is running with `docker ps`.
- **Qdrant version warning:** the client (1.15.1) is older than the `latest` server image. It is harmless. Upgrade `qdrant-client` or pin the image tag to silence it.
- **`fastapi dev` cannot find a file:** run it from the project root and pass the path, as in `fastapi dev main.py`.
