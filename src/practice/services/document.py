from datetime import UTC, datetime
from uuid import UUID, uuid4

from practice.exceptions import DocumentNotFoundError
from practice.repositories.document import DocumentRepository
from practice.schemas.document import DocumentCreate, DocumentResponse, DocumentUpdate


class DocumentService:
    def __init__(self, repository: DocumentRepository) -> None:
        self._repository = repository

    async def create_document(self, data: DocumentCreate) -> DocumentResponse:
        now = datetime.now(UTC)
        document = DocumentResponse(
            id=uuid4(),
            title=data.title,
            content=data.content,
            tags=data.tags,
            created_at=now,
            updated_at=now,
        )
        return await self._repository.save(document)

    async def list_documents(
        self, *, tag: str | None = None, limit: int = 20, offset: int = 0
    ) -> list[DocumentResponse]:
        normalized_tag = tag.strip().lower() if tag is not None else None
        return await self._repository.find_all(
            tag=normalized_tag, limit=limit, offset=offset
        )

    async def get_document(self, document_id: UUID) -> DocumentResponse:
        document = await self._repository.find_by_id(document_id)
        if document is None:
            raise DocumentNotFoundError(document_id)
        return document

    async def update_document(
        self, document_id: UUID, data: DocumentUpdate
    ) -> DocumentResponse:
        document = await self._repository.find_by_id(document_id)
        if document is None:
            raise DocumentNotFoundError(document_id)
        update_data = data.model_dump(exclude_unset=True, exclude_none=True)
        update_data["updated_at"] = datetime.now(UTC)
        updated_document = document.model_copy(update=update_data)
        return await self._repository.save(updated_document)

    async def delete_document(self, document_id: UUID) -> None:
        if not await self._repository.delete(document_id):
            raise DocumentNotFoundError(document_id)
