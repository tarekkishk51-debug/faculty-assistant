from contextlib import asynccontextmanager

import structlog
from fastapi import Depends, FastAPI

from app import errors_http, schemas
from app.core.config import Settings
from app.deps import get_assistant, get_requests
from app.providers.llm import LLMProvider
from app.routes_documents import router as documents_router
from app.services.assistant import Assistant
from app.services.requests import Requests


@asynccontextmanager
async def lifespan(app: FastAPI):
    s = Settings()
    app.state.settings = s
    app.state.assistant = Assistant(LLMProvider(s))
    app.state.requests = Requests()
    structlog.get_logger().info("startup", model=s.llm_model)
    yield


app = FastAPI(title="Faculty Assistant", lifespan=lifespan)
errors_http.register(app)
app.include_router(documents_router)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(body: schemas.AskIn, svc=Depends(get_assistant)):
    return svc.ask(body.question)


@app.post("/requests", status_code=201)
def create_request(body: schemas.RequestIn, svc=Depends(get_requests)):
    return svc.create(body.action, body.course_code)


@app.post("/requests/{rid}/confirm")
def confirm_request(rid: str, svc=Depends(get_requests)):
    return svc.confirm(rid)
