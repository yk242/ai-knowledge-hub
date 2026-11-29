from typing import Protocol
from uuid import UUID

from practice.schemas.document import DocumentResponse


class DocumentRepository(Protocol):
    def save(self, document: DocumentResponse) -> DocumentResponse: ...
    def find_by_id(self, document_id: UUID) -> DocumentResponse | None: ...
    def find_all(
        self, *, tag: str | None = None, limit: int = 20, offset: int = 0
    ) -> list[DocumentResponse]: ...
    def delete(self, document_id: UUID) -> bool: ...


class InMemoryDocumentRepository:
    def __init__(self) -> None:
        self._documents: dict[UUID, DocumentResponse] = {}

    def save(self, document: DocumentResponse) -> DocumentResponse:
        self._documents[document.id] = document
        return document

    def find_by_id(self, document_id: UUID) -> DocumentResponse | None:
        return self._documents.get(document_id)

    def find_all(
        self, *, tag: str | None = None, limit: int = 20, offset: int = 0
    ) -> list[DocumentResponse]:
        items = list(self._documents.values())
        if tag is not None:
            items = [document for document in items if tag in document.tags]
        return items[offset : offset + limit]

    def delete(self, document_id: UUID) -> bool:
        return self._documents.pop(document_id, None) is not None
