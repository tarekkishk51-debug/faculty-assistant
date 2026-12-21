import os, tempfile
os.environ["LLM_API_KEY"] = "test"
os.environ["UPLOAD_DIR"] = tempfile.mkdtemp()
from fastapi.testclient import TestClient
from app.main import app

with TestClient(app) as c:
    c.app.state.assistant.llm.complete = lambda s, u: "fake"
    up = lambda n, d: c.post("/documents", files={"file": (n, d)}).status_code
    assert c.get("/health").status_code == 200
    assert up("a.exe", b"x") == 415 and up("a.pdf", b"not pdf") == 415
    assert up("a.pdf", b"%PDF-broken") == 422
    assert up("big.txt", b"a" * 5_000_001) == 413
    assert up("r.md", open("data/samples/regulation.md", "rb").read()) == 201
    assert c.post("/ask", json={"question": "الحد الأقصى للتسجيل"}).json()["sources"]
    rid = c.post("/requests", json={"action": "drop", "course_code": "BIO301"}).json()["id"]
    assert c.post(f"/requests/{rid}/confirm").status_code == 200
    assert c.post(f"/requests/{rid}/confirm").status_code == 409
    assert c.post("/requests/no/confirm").status_code == 404
    assert "error" in c.post("/ask", json={}).json()
print("ALL OK")
