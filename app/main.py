
from fastapi import FastAPI
from app.database import Base, engine
from app import models
from app.documents import router as document_router

from app.chat import router as chat_router
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Interview RAG API",
    description="Document-based conversational AI with interview booking",
    version="1.0.0",
)



# Register document upload API
app.include_router(document_router)




app.include_router(chat_router)


@app.get("/")
def home():
    return {
        "message": "Smart Interview RAG API is running!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
