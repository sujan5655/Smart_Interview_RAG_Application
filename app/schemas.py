
from pydantic import BaseModel
from typing import Literal


class DocumentResponse(BaseModel):
    message: str
    document_id: int
    filename: str
    total_chunks: int
    chunking_strategy: Literal["fixed", "recursive"]
