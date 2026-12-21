import re
from pathlib import Path
from uuid import uuid4

from pypdf import PdfReader

from app.core.errors import BadDocument, FileTooLarge, UnsupportedFile

ALLOWED = {".pdf", ".txt", ".md"}


def check(name: str, data: bytes, limit: int) -> str:
    ext = Path(name).suffix.lower()
    if ext not in ALLOWED:
        raise UnsupportedFile("Only pdf, txt and md are allowed")
    if len(data) > limit:
        raise FileTooLarge("File is too large")
    is_pdf = data.startswith(b"%PDF-")
    if (ext == ".pdf") != is_pdf or (not is_pdf and b"\x00" in data[:1024]):
        raise UnsupportedFile("File content does not match its extension")
    return ext


def load(path: Path, ext: str) -> list[tuple[str, str]]:
    try:
        if ext == ".pdf":
            return [(f"page {i}", p.extract_text() or "") for i, p in enumerate(PdfReader(path).pages, 1)]
        text = path.read_text(encoding="utf-8-sig")
    except Exception as e:
        raise BadDocument("Could not read the file") from e
    if ext == ".txt":
        return [("text", text)]
    parts = re.split(r"(?m)^(?=#{1,6} )", text)
    return [(p.splitlines()[0].lstrip("# "), p) for p in parts if p.strip()]


def chunk(text: str, size: int = 800, overlap: int = 120) -> list[str]:
    text = " ".join(text.split())
    if not text:
        return []
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), size - overlap)]


def ingest(name: str, data: bytes, upload_dir: str, limit: int) -> list[dict]:
    ext = check(name, data, limit)
    folder = Path(upload_dir)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{uuid4().hex}{ext}"
    path.write_bytes(data)
    try:
        chunks = [{"source": Path(name).name, "section": sec, "text": c}
                  for sec, text in load(path, ext) for c in chunk(text)]
        if not chunks:
            raise BadDocument("No text found in the file")
    except BadDocument:
        path.unlink()
        raise
    return chunks
