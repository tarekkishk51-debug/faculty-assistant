from fastapi import APIRouter, Depends, UploadFile

from app.deps import get_assistant, get_settings
from app.services.documents import ingest

router = APIRouter()


@router.post("/documents", status_code=201)
def upload(file: UploadFile, s=Depends(get_settings), svc=Depends(get_assistant)):
    data = file.file.read(s.max_upload_bytes + 1)
    chunks = ingest(file.filename or "", data, s.upload_dir, s.max_upload_bytes)
    svc.add(chunks)
    return {"filename": file.filename, "chunks": len(chunks)}
