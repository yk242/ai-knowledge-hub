from datetime import datetime
from typing import Any
from uuid import uuid4

from httpx2 import AsyncClient

DOCUMENTS_PATH = "/api/v1/documents"


async def test_crud_flow_with_postgres(db_client: AsyncClient) -> None:
    create_data = await _create_document(db_client)
    document_id = create_data["id"]

    get_res = await db_client.get(f"{DOCUMENTS_PATH}/{document_id}")
    assert get_res.status_code == 200
    get_data = get_res.json()
    assert get_data["title"] == "FastAPI Document"
    assert get_data["content"] == "content"
    assert get_data["tags"] == ["python"]

    update_res = await db_client.patch(
        f"{DOCUMENTS_PATH}/{document_id}",
        json={"title": " Update Document ", "content": "Update Content", "tags": []},
    )
    assert update_res.status_code == 200
    update_data = update_res.json()
    created_at = datetime.fromisoformat(update_data["created_at"])
    assert update_data["id"] == document_id
    assert update_data["title"] == "Update Document"
    assert update_data["content"] == "Update Content"
    assert update_data["tags"] == []
    assert created_at == datetime.fromisoformat(create_data["created_at"])
    assert datetime.fromisoformat(update_data["updated_at"]) > created_at

    delete_res = await db_client.delete(f"{DOCUMENTS_PATH}/{document_id}")
    assert delete_res.status_code == 204

    no_data = await db_client.get(f"{DOCUMENTS_PATH}/{document_id}")
    assert no_data.status_code == 404


async def test_search_filters_and_paginates(db_client: AsyncClient) -> None:
    await _create_document(db_client, title="First Document", content="First")
    await _create_document(
        db_client, title="Second Document", content="Second", tags=["java"]
    )
    third_data = await _create_document(
        db_client, title="Third Document", content="Third"
    )

    response = await db_client.get(
        DOCUMENTS_PATH, params={"tag": " Python", "limit": 1, "offset": 1}
    )
    assert response.status_code == 200
    response_data = response.json()
    assert len(response_data) == 1
    assert response_data[0]["id"] == third_data["id"]
    assert response_data[0]["title"] == "Third Document"
    assert response_data[0]["content"] == "Third"
    assert response_data[0]["tags"] == ["python"]
    assert response_data[0]["created_at"] == third_data["created_at"]
    assert response_data[0]["updated_at"] == third_data["updated_at"]


async def test_not_found(db_client: AsyncClient) -> None:
    not_found_id = uuid4()
    response = await db_client.get(f"{DOCUMENTS_PATH}/{not_found_id}")
    assert response.status_code == 404
    assert response.json()["detail"] == "Document not found"


async def _create_document(
    db_client: AsyncClient,
    *,
    title: str = " FastAPI Document ",
    content: str = "content",
    tags: list[str] | None = None,
) -> dict[str, Any]:
    response = await db_client.post(
        DOCUMENTS_PATH,
        json={
            "title": title,
            "content": content,
            "tags": ["Python"] if tags is None else tags,
        },
    )
    assert response.status_code == 201
    return response.json()
