
from fastapi import APIRouter, UploadFile, File, Depends, Form, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Document
from app.ingestion import extract_text
from app.chunking import fixed_chunking, recursive_chunking
from app.embeddings import generate_embeddings
from app.vector_db import create_collection, store_vectors

router = APIRouter()


@router.post("/documents/upload")
async def upload_document(
    file: UploadFile = File(...),
    chunking_strategy: str = Form("fixed"),
    db: Session = Depends(get_db)
):

    filename = file.filename.lower()

    if not filename.endswith((".pdf", ".txt")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are allowed"
        )

    content = await file.read()

    # Extract text
    text = extract_text(filename, content)

    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="Document contains no readable text"
        )

    # Chunk text
    if chunking_strategy == "fixed":
        chunks = fixed_chunking(text)

    elif chunking_strategy == "recursive":
        chunks = recursive_chunking(text)

    else:
        raise HTTPException(
            status_code=400,
            detail="Invalid chunking strategy"
        )

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Save document metadata
    document = Document(
        filename=filename,
        file_type=filename.split(".")[-1],
        chunking_strategy=chunking_strategy,
        total_chunks=len(chunks)
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    # Store vectors in Qdrant
    create_collection()

    store_vectors(
        chunks,
        embeddings,
        document.id,
        filename
    )

    return {
        "message": "Document uploaded successfully",
        "document_id": document.id,
        "filename": filename,
        "total_chunks": len(chunks),
        "chunking_strategy": chunking_strategy
    }
