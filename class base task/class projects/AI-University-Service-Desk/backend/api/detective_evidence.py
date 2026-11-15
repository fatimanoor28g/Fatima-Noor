
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db.models import DetectiveCase

from backend.rag.detective_ingest import ingest_case_evidence
from backend.rag.detective_retriever import search_evidence


router = APIRouter(
    prefix="/api/cases",
    tags=["Detective Evidence"],
)


@router.post("/{case_id}/evidence")
async def upload_evidence(
    case_id: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    case = db.query(DetectiveCase).filter(
        DetectiveCase.id == case_id
    ).first()

    if not case:
        raise HTTPException(
            status_code=404,
            detail="Case not found.",
        )

    if not file.filename or not file.filename.lower().endswith(".txt"):
        raise HTTPException(
            status_code=400,
            detail="Only TXT files are allowed.",
        )

    content_bytes = await file.read()

    if len(content_bytes) > 2 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 2 MB.",
        )

    try:
        content = content_bytes.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="File must use UTF-8 encoding.",
        )

    try:
        result = ingest_case_evidence(
            case_id=case_id,
            filename=file.filename,
            content=content,
        )

        return {
            "success": True,
            "message": "Evidence uploaded successfully.",
            **result,
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        )


@router.get("/{case_id}/evidence")
def list_case_evidence(
    case_id: str,
    db: Session = Depends(get_db),
):
    case = db.query(DetectiveCase).filter(
        DetectiveCase.id == case_id
    ).first()

    if not case:
        raise HTTPException(
            status_code=404,
            detail="Case not found.",
        )

    results = search_evidence(
        case_id=case_id,
        query="All available evidence documents and records",
        limit=50,
    )

    sources = sorted({
        item["source"]
        for item in results
    })

    return {
        "case_id": case_id,
        "evidence": sources,
        "results": results,
    }
