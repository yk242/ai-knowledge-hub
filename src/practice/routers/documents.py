from uuid import UUID

from fastapi import APIRouter, Query

from practice.dependencies import DocumentServiceDep
from practice.schemas.document import DocumentCreate, DocumentResponse, DocumentUpdate

router = APIRouter(prefix="/api/v1/documents", tags=["documents"])


@router.post("", response_model=DocumentResponse, status_code=201)
async def create_document(
    body: DocumentCreate, service: DocumentServiceDep
) -> DocumentResponse:
    return await service.create_document(body)


@router.get("", response_model=list[DocumentResponse])
async def list_documents(
    service: DocumentServiceDep,
    tag: str | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> list[DocumentResponse]:
    return await service.list_documents(tag=tag, limit=limit, offset=offset)


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: UUID, service: DocumentServiceDep
) -> DocumentResponse:
    return await service.get_document(document_id)


@router.patch("/{document_id}", response_model=DocumentResponse)
async def update_document(
    document_id: UUID, body: DocumentUpdate, service: DocumentServiceDep
) -> DocumentResponse:
    return await service.update_document(document_id, body)


@router.delete("/{document_id}", status_code=204)
async def delete_document(document_id: UUID, service: DocumentServiceDep) -> None:
    await service.delete_document(document_id)
