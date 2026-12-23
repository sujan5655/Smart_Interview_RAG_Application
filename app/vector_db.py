
from qdrant_client import QdrantClient, models
from uuid import uuid4

client = QdrantClient(url="http://localhost:6333")

COLLECTION_NAME = "documents"


# Create collection
def create_collection():

    if not client.collection_exists(COLLECTION_NAME):

        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=384,
                distance=models.Distance.COSINE
            )
        )


# Store document chunks and embeddings
def store_vectors(chunks, embeddings, document_id, filename):

    points = []

    for i in range(len(chunks)):

        point = models.PointStruct(
            id=str(uuid4()),
            vector=embeddings[i],
            payload={
                "text": chunks[i],
                "document_id": document_id,
                "filename": filename
            }
        )

        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )


# Search similar documents
def search_vectors(embedding, limit=5):

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=embedding,
        limit=limit,
        with_payload=True
    )

    chunks = []

    for result in results.points:
        chunks.append(result.payload["text"])

    return chunks
