# Smart Interview RAG API

An AI-powered backend application built with **FastAPI** that supports document ingestion, conversational Retrieval-Augmented Generation (RAG), and AI-powered interview booking.

The application allows users to upload PDF and TXT documents, ask questions about their content through natural conversation, and schedule interviews using an LLM-powered booking assistant.

## Features

### 1. Document Ingestion API

- Upload PDF and TXT documents.
- Extract text from uploaded documents.
- Supports two chunking strategies:
  - Fixed-size chunking
  - Recursive chunking
- Generate text embeddings using Sentence Transformers.
- Store document vectors in Qdrant.
- Save document metadata in SQLite.

### 2. Conversational RAG API

- Custom RAG implementation without RetrievalQAChain.
- Retrieve relevant document chunks using Qdrant similarity search.
- Generate contextual answers using Groq LLM.
- Maintain multi-turn conversations using Redis.
- Support session-based conversation history.

### 3. AI-Powered Interview Booking

- Recognize interview booking requests.
- Collect interview details through natural conversation.
- Extract booking information using an LLM.
- Collect the following information:
  - Full name
  - Email address
  - Interview date
  - Interview time
- Confirm or cancel interview bookings.
- Store confirmed bookings in SQLite.

## Technology Stack

| Technology            | Purpose                      |
| --------------------- | ---------------------------- |
| Python                | Backend programming          |
| FastAPI               | REST API framework           |
| Groq                  | LLM inference                |
| Sentence Transformers | Text embeddings              |
| all-MiniLM-L6-v2      | Embedding model              |
| Qdrant                | Vector database              |
| Redis                 | Conversation memory          |
| SQLite                | Metadata and booking storage |
| SQLAlchemy            | Database ORM                 |
| PyMuPDF               | PDF text extraction          |
| Docker                | Running Redis and Qdrant     |

## Architecture

```text
                  Client
                    |
                    v
                FastAPI
                    |
          +---------+---------+
          |                   |
          v                   v
   Document Ingestion    Conversational RAG
          |                   |
          v                   v
    Text Extraction       Redis Memory
          |                   |
          v                   v
      Chunking           User Intent
          |                   |
          v             +-----+------+
     Embeddings         |            |
          |             v            v
          v          RAG Search   Interview Booking
       Qdrant            |            |
          |              v            v
          |            Groq        SQLite
          |              |
          +--------------+
                 |
                 v
             Response
```

## Project Structure

```text
smart-interview-rag/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── documents.py
│   ├── ingestion.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_db.py
│   ├── chat.py
│   ├── rag.py
│   ├── memory.py
│   └── booking.py
│
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.10 or later
- Docker Desktop
- Git
- A Groq API key

### 1. Clone the repository

```bash
git clone https://github.com/sujan5655/Smart_Interview_RAG_Application.git
cd smart-interview-rag
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Obtain your API key from [Groq Console](https://console.groq.com/).

### 5. Start Redis and Qdrant

Run:

```bash
docker compose up -d
```

This starts:

| Service | Address               |
| ------- | --------------------- |
| Qdrant  | http://localhost:6333 |
| Redis   | localhost:6379        |

### 6. Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

Interactive API documentation is available through Swagger UI:

**http://127.0.0.1:8000/docs**

### API 1: Document Ingestion

**Endpoint:** `POST /documents/upload`

Uploads a PDF or TXT document, extracts its text, applies the selected chunking strategy, generates embeddings, and stores the vectors in Qdrant.

**Request parameters:**

| Parameter         | Type   | Description            |
| ----------------- | ------ | ---------------------- |
| file              | File   | PDF or TXT document    |
| chunking_strategy | String | `fixed` or `recursive` |

**Example response:**

```json
{
  "message": "Document uploaded successfully",
  "document_id": 1,
  "filename": "sample.pdf",
  "total_chunks": 10,
  "chunking_strategy": "fixed"
}
```

### API 2: Conversational RAG and Interview Booking

**Endpoint:** `POST /chat`

Accepts user messages and maintains conversations using a session ID.

**Request body:**

```json
{
  "session_id": "user_001",
  "message": "What is this document about?"
}
```

**Example response:**

```json
{
  "session_id": "user_001",
  "question": "What is this document about?",
  "answer": "The document explains..."
}
```

#### Interview Booking Example

Users can start an interview booking through natural conversation.

**User:**

```text
I want to book an interview.
```

**Assistant:**

```text
Sure! Let's book your interview.
What is your full name?
```

The assistant collects the user's name, email, preferred date, and time.

After collecting all details, it displays the booking summary and asks for confirmation.

Once confirmed, the booking is stored in SQLite.

## Database Responsibilities

| Database | Stored Information                                 |
| -------- | -------------------------------------------------- |
| Qdrant   | Document embeddings and text chunks                |
| Redis    | Chat history and temporary booking state           |
| SQLite   | Document metadata and confirmed interview bookings |

## Chunking Strategies

**Fixed-size chunking**

Divides extracted document text into chunks of a predefined character length with overlapping content.

**Recursive chunking**

Splits document text using paragraph, newline, and sentence separators while attempting to preserve meaningful text boundaries.

## Project Constraints

This implementation follows the assignment requirements:

- FastAPI-based REST backend.
- Two main REST API endpoints.
- PDF and TXT document ingestion.
- Two selectable chunking strategies.
- Vector database integration using Qdrant.
- SQL database integration using SQLite.
- Custom RAG implementation.
- Redis-based conversational memory.
- Multi-turn conversations.
- LLM-powered interview booking.
- No FAISS or ChromaDB.
- No RetrievalQAChain.
- No frontend interface.

## Future Improvements

- Add comprehensive unit and integration tests.
- Improve booking intent detection and validation.
- Add document deletion and update functionality.
- Improve retrieval accuracy with reranking.
- Add better error handling and logging.
- Add authentication and authorization.
