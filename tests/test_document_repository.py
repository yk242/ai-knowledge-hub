from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

from sqlalchemy.ext.asyncio import AsyncSession

from practice.repositories.sqlalchemy_document import SqlAlchemyDocumentRepository
from practice.schemas.document import DocumentResponse


async def test_save_and_find_by_id(db_session: AsyncSession) -> None:
    repo = SqlAlchemyDocumentRepository(db_session)
    document = _create_document()

    await repo.save(document)

    fetched = await repo.find_by_id(document.id)

    assert fetched is not None
    assert fetched.id == document.id
    assert fetched.title == "Sample Document"
    assert fetched.content == "Sample Content"
    assert fetched.tags == ["python", "fastapi"]
    assert fetched.created_at == document.created_at
    assert fetched.updated_at == document.updated_at

    no_data = await repo.find_by_id(uuid4())

    assert no_data is None


async def test_update(db_session: AsyncSession) -> None:
    repo = SqlAlchemyDocumentRepository(db_session)

    document = _create_document()

    await repo.save(document)

    fetched = await repo.find_by_id(document.id)
    assert fetched is not None

    updated_document = _create_document(
        document_id=fetched.id,
        title="Update Document",
        content="Update Content",
        tags=[],
        created_at=fetched.created_at,
        updated_at=fetched.updated_at + timedelta(seconds=1),
    )
    await repo.save(updated_document)

    saved = await repo.find_by_id(fetched.id)

    assert saved is not None
    assert saved.title == "Update Document"
    assert saved.content == "Update Content"
    assert saved.tags == []
    assert fetched.created_at == saved.created_at
    assert saved.updated_at > fetched.updated_at


async def test_find_all_filters_and_paginates(db_session: AsyncSession) -> None:
    repo = SqlAlchemyDocumentRepository(db_session)
    base_time = datetime.now(UTC)

    first = _create_document(
        title="First Document",
        content="First",
        created_at=base_time,
        updated_at=base_time,
    )
    second = _create_document(
        title="Second Document",
        content="Second",
        tags=["java"],
        created_at=base_time + timedelta(seconds=1),
        updated_at=base_time + timedelta(seconds=1),
    )
    third = _create_document(
        title="Third Document",
        content="Third",
        created_at=base_time + timedelta(seconds=2),
        updated_at=base_time + timedelta(seconds=2),
    )

    await repo.save(first)
    await repo.save(second)
    await repo.save(third)

    results = await repo.find_all(tag="python", limit=1, offset=1)
    assert len(results) == 1
    assert results[0].id == third.id
    assert results[0].title == "Third Document"
    assert results[0].content == "Third"
    assert results[0].tags == ["python", "fastapi"]
    assert results[0].created_at == third.created_at
    assert results[0].updated_at == third.updated_at


async def test_delete(db_session: AsyncSession) -> None:
    repo = SqlAlchemyDocumentRepository(db_session)
    document = _create_document()
    await repo.save(document)
    assert await repo.delete(document.id) is True
    assert await repo.find_by_id(document.id) is None
    assert await repo.delete(uuid4()) is False


def _create_document(
    *,
    document_id: UUID | None = None,
    title: str = "Sample Document",
    content: str = "Sample Content",
    tags: list[str] | None = None,
    created_at: datetime | None = None,
    updated_at: datetime | None = None,
) -> DocumentResponse:
    now = datetime.now(UTC)
    return DocumentResponse(
        id=uuid4() if document_id is None else document_id,
        title=title,
        content=content,
        tags=["python", "fastapi"] if tags is None else tags,
        created_at=now if created_at is None else created_at,
        updated_at=now if updated_at is None else updated_at,
    )
