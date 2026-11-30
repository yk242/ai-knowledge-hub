from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from practice.db.session import get_db_session
from practice.repositories.document import DocumentRepository
from practice.repositories.sqlalchemy_document import SqlAlchemyDocumentRepository
from practice.services.document import DocumentService


def get_document_repository(
    session: Annotated[AsyncSession, Depends(get_db_session)],
) -> DocumentRepository:
    return SqlAlchemyDocumentRepository(session)


def get_document_service(
    repository: Annotated[DocumentRepository, Depends(get_document_repository)],
) -> DocumentService:
    return DocumentService(repository)


DocumentServiceDep = Annotated[DocumentService, Depends(get_document_service)]
