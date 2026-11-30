from uuid import UUID

from sqlalchemy import any_, select
from sqlalchemy.ext.asyncio import AsyncSession

from practice.models.document import DocumentModel
from practice.schemas.document import DocumentResponse


class SqlAlchemyDocumentRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save(self, document: DocumentResponse) -> DocumentResponse:
        model = DocumentModel(
            id=document.id,
            title=document.title,
            content=document.content,
            tags=document.tags,
            created_at=document.created_at,
            updated_at=document.updated_at,
        )
        await self._session.merge(model)
        await self._session.commit()
        return document

    async def find_by_id(self, document_id: UUID) -> DocumentResponse | None:
        model = await self._session.get(DocumentModel, document_id)
        if model is None:
            return None
        return self._to_response(model)

    async def find_all(
        self, *, tag: str | None = None, limit: int = 20, offset: int = 0
    ) -> list[DocumentResponse]:
        stmt = select(DocumentModel)
        if tag is not None:
            stmt = stmt.where(any_(DocumentModel.tags) == tag)
        stmt = stmt.order_by(DocumentModel.created_at.asc()).offset(offset).limit(limit)
        result = await self._session.scalars(stmt)
        return [self._to_response(row) for row in result]

    async def delete(self, document_id: UUID) -> bool:
        model = await self._session.get(DocumentModel, document_id)
        if model is None:
            return False
        await self._session.delete(model)
        await self._session.commit()
        return True

    def _to_response(self, model: DocumentModel) -> DocumentResponse:
        return DocumentResponse(
            id=model.id,
            title=model.title,
            content=model.content,
            tags=model.tags,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )
