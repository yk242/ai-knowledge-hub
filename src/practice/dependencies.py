from typing import Annotated

from fastapi import Depends

from practice.repositories.document import (
    DocumentRepository,
    InMemoryDocumentRepository,
)
from practice.services.document import DocumentService

_document_repository = InMemoryDocumentRepository()


def get_document_repository() -> DocumentRepository:
    return _document_repository


def get_document_service(
    repository: Annotated[DocumentRepository, Depends(get_document_repository)],
) -> DocumentService:
    return DocumentService(repository)


DocumentServiceDep = Annotated[DocumentService, Depends(get_document_service)]
