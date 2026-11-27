
from unittest.mock import patch


def test_create_branch_photo(client):
    response = client.post(
        "/api/v1/branch-photos/",
        json={
            "branch_id": 501,
            "photo_url": "https://example.com/salon.jpg"
        }
    )

    assert response.status_code == 201
    assert response.json()["branch_id"] == 501
    assert response.json()["photo_url"] == "https://example.com/salon.jpg"


def test_get_branch_photos(client):
    client.post(
        "/api/v1/branch-photos/",
        json={
            "branch_id": 502,
            "photo_url": "https://example.com/photo.jpg"
        }
    )

    response = client.get("/api/v1/branch-photos/502")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_update_branch_photo(client):
    created = client.post(
        "/api/v1/branch-photos/",
        json={
            "branch_id": 503,
            "photo_url": "https://example.com/old.jpg"
        }
    )

    photo_id = created.json()["id"]

    response = client.put(
        f"/api/v1/branch-photos/{photo_id}",
        json={"photo_url": "https://example.com/new.jpg"}
    )

    assert response.status_code == 200
    assert response.json()["photo_url"] == "https://example.com/new.jpg"


def test_delete_branch_photo(client):
    created = client.post(
        "/api/v1/branch-photos/",
        json={
            "branch_id": 504,
            "photo_url": "https://example.com/delete.jpg"
        }
    )

    photo_id = created.json()["id"]

    response = client.delete(
        f"/api/v1/branch-photos/{photo_id}"
    )

    assert response.status_code == 204


def test_get_non_existing_branch_photos(client):
    response = client.get("/api/v1/branch-photos/9999")

    assert response.status_code == 200
    assert response.json() == []


def test_update_missing_photo(client):
    response = client.put(
        "/api/v1/branch-photos/9999",
        json={"photo_url": "https://example.com/new.jpg"}
    )

    assert response.status_code == 404


def test_delete_missing_photo(client):
    response = client.delete("/api/v1/branch-photos/9999")

    assert response.status_code == 404


def test_invalid_branch_id_for_upload(client):
    response = client.post(
        "/api/v1/branch-photos/upload/0",
        files={
            "file": ("salon.jpg", b"fake-image", "image/jpeg")
        }
    )

    assert response.status_code == 422


def test_upload_branch_photo_success(client):
    with patch(
        "app.api.routes.branch_photos.upload_salon_photo",
        return_value="https://example.com/uploaded-salon.jpg"
    ) as mock_upload:

        response = client.post(
            "/api/v1/branch-photos/upload/505",
            files={
                "file": (
                    "salon.jpg",
                    b"fake-image-content",
                    "image/jpeg"
                )
            }
        )

    assert response.status_code == 201
    assert response.json()["branch_id"] == 505
    assert response.json()["photo_url"] == "https://example.com/uploaded-salon.jpg"
    mock_upload.assert_called_once()


def test_upload_branch_photo_failure(client):
    with patch(
        "app.api.routes.branch_photos.upload_salon_photo",
        side_effect=Exception("Storage unavailable")
    ):

        response = client.post(
            "/api/v1/branch-photos/upload/506",
            files={
                "file": (
                    "salon.jpg",
                    b"fake-image-content",
                    "image/jpeg"
                )
            }
        )

    assert response.status_code == 502
    assert response.json()["detail"] == "Photo upload failed. Please try again."
