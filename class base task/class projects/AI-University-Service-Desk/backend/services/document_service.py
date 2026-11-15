import hashlib

from backend.db.models import Document


def save_document_record(
    db,
    filename: str,
    title: str,
    content: str,
    uploaded_by: int = None
):
    content_hash = hashlib.sha256(
        content.encode("utf-8")
    ).hexdigest()

    existing = db.query(Document).filter(
        Document.content_hash == content_hash
    ).first()

    if existing:
        return existing

    document = Document(
        filename=filename,
        title=title,
        content_hash=content_hash,
        status="pending",
        uploaded_by=uploaded_by
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    return document
