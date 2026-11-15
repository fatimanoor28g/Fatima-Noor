from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db.models import Document
from backend.services.document_service import save_document_record
from backend.rag.vectorstore import get_vector_store
from langchain_core.documents import Document as LangChainDocument


router = APIRouter(prefix="/documents", tags=["Documents"])

DATA_FOLDER = Path("sample_data")
DATA_FOLDER.mkdir(exist_ok=True)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.filename or not file.filename.lower().endswith(".txt"):
        raise HTTPException(
            status_code=400,
            detail="Only TXT files are allowed."
        )

    filename = Path(file.filename).name
    content = (await file.read()).decode("utf-8")

    if not content.strip():
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    record = save_document_record(
        db,
        filename,
        filename,
        content
    )

    if record.status == "pending":
        vector_store = get_vector_store()

        ids = vector_store.add_documents([
            LangChainDocument(
                page_content=content,
                metadata={"source": filename}
            )
        ])

        record.astra_document_id = ids[0] if ids else None
        record.status = "indexed"
        db.commit()
        db.refresh(record)

    return {
        "message": "Document uploaded and indexed successfully.",
        "document_id": record.id,
        "filename": record.filename,
        "status": record.status
    }


@router.get("/")
def list_documents(db: Session = Depends(get_db)):
    documents = db.query(Document).order_by(
        Document.created_at.desc()
    ).all()

    return [
        {
            "id": item.id,
            "filename": item.filename,
            "title": item.title,
            "status": item.status
        }
        for item in documents
    ]