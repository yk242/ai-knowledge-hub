from uuid import UUID

from fastapi import APIRouter, Query

from practice.dependencies import DocumentServiceDep
from practice.schemas.document import DocumentCreate, DocumentResponse, DocumentUpdate

router = APIRouter(prefix="/api/v1/documents", tags=["documents"])


@router.post("", response_model=DocumentResponse, status_code=201)
def create_document(
    body: DocumentCreate, service: DocumentServiceDep
) -> DocumentResponse:
    return service.create_document(body)


@router.get("", response_model=list[DocumentResponse])
def list_documents(
    service: DocumentServiceDep,
    tag: str | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> list[DocumentResponse]:
    return service.list_documents(tag=tag, limit=limit, offset=offset)


@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(document_id: UUID, service: DocumentServiceDep) -> DocumentResponse:
    return service.get_document(document_id)


@router.patch("/{document_id}", response_model=DocumentResponse)
def update_document(
    document_id: UUID, body: DocumentUpdate, service: DocumentServiceDep
) -> DocumentResponse:
    return service.update_document(document_id, body)


@router.delete("/{document_id}", status_code=204)
def delete_document(document_id: UUID, service: DocumentServiceDep) -> None:
    service.delete_document(document_id)
