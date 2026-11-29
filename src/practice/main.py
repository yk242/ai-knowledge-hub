from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from practice.exceptions import DocumentNotFoundError
from practice.routers.documents import router as documents_router

app = FastAPI(title="AI Knowledge Hub")


@app.exception_handler(DocumentNotFoundError)
def handle_document_not_found(
    request: Request, exc: DocumentNotFoundError
) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": "Document not found"})


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


app.include_router(documents_router)
