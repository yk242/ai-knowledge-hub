from uuid import uuid4

import pytest

from practice.exceptions import DocumentNotFoundError
from practice.repositories.document import InMemoryDocumentRepository
from practice.schemas.document import DocumentCreate, DocumentResponse, DocumentUpdate
from practice.services.document import DocumentService


@pytest.fixture
def service() -> DocumentService:
    return DocumentService(InMemoryDocumentRepository())


def test_create_and_get_document(service: DocumentService) -> None:
    created = _create_document(service)
    fetched = service.get_document(created.id)
    assert fetched.id == created.id
    assert fetched.title == "Test"
    assert fetched.content == "This is test doc"
    assert fetched.tags == ["java"]


def test_update_document(service: DocumentService) -> None:
    created = _create_document(service)
    updated = service.update_document(created.id, DocumentUpdate(content="New content"))
    assert updated.title == "Test"
    assert updated.content == "New content"
    assert updated.tags == ["java"]
    assert updated.created_at == created.created_at
    assert updated.updated_at > updated.created_at


def test_list_documents_by_tag(service: DocumentService) -> None:
    _create_document(service)
    _create_document(service, tags=["python"])
    documents = service.list_documents(tag=" Java ")
    assert len(documents) == 1
    assert documents[0].title == "Test"
    assert documents[0].content == "This is test doc"
    assert documents[0].tags == ["java"]


def test_get_document_not_found(service: DocumentService) -> None:
    missing_id = uuid4()
    with pytest.raises(DocumentNotFoundError) as exc_info:
        service.get_document(missing_id)
    assert exc_info.value.document_id == missing_id


def test_update_document_not_found(service: DocumentService) -> None:
    missing_id = uuid4()
    with pytest.raises(DocumentNotFoundError) as exc_info:
        service.update_document(missing_id, data=DocumentUpdate(title="New title"))
    assert exc_info.value.document_id == missing_id


def test_delete_document_not_found(service: DocumentService) -> None:
    missing_id = uuid4()
    with pytest.raises(DocumentNotFoundError) as exc_info:
        service.delete_document(missing_id)
    assert exc_info.value.document_id == missing_id


def _create_document(
    service: DocumentService,
    *,
    title: str = "Test",
    content: str = "This is test doc",
    tags: list[str] | None = None,
) -> DocumentResponse:
    return service.create_document(
        DocumentCreate(
            title=title, content=content, tags=["java"] if tags is None else tags
        )
    )
