
def test_create_amenity(client):
    response = client.post(
        "/api/v1/branch-amenities/",
        json={
            "branch_id": 401,
            "amenity_name": "WiFi",
            "is_available": True
        }
    )
    assert response.status_code == 201
    assert response.json()["amenity_name"] == "WiFi"


def test_get_branch_amenities(client):
    client.post(
        "/api/v1/branch-amenities/",
        json={
            "branch_id": 402,
            "amenity_name": "Parking",
            "is_available": True
        }
    )

    response = client.get("/api/v1/branch-amenities/402")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_update_amenity(client):
    created = client.post(
        "/api/v1/branch-amenities/",
        json={
            "branch_id": 403,
            "amenity_name": "WiFi",
            "is_available": True
        }
    )

    amenity_id = created.json()["id"]

    response = client.put(
        f"/api/v1/branch-amenities/{amenity_id}",
        json={"is_available": False}
    )

    assert response.status_code == 200
    assert response.json()["is_available"] is False


def test_delete_amenity(client):
    created = client.post(
        "/api/v1/branch-amenities/",
        json={
            "branch_id": 404,
            "amenity_name": "Parking",
            "is_available": True
        }
    )

    amenity_id = created.json()["id"]

    response = client.delete(
        f"/api/v1/branch-amenities/{amenity_id}"
    )

    assert response.status_code == 204


def test_duplicate_amenity(client):
    amenity_data = {
        "branch_id": 405,
        "amenity_name": "WiFi",
        "is_available": True
    }

    client.post("/api/v1/branch-amenities/", json=amenity_data)
    response = client.post(
        "/api/v1/branch-amenities/",
        json=amenity_data
    )

    assert response.status_code == 409


def test_invalid_branch_id(client):
    response = client.post(
        "/api/v1/branch-amenities/",
        json={
            "branch_id": -1,
            "amenity_name": "WiFi",
            "is_available": True
        }
    )

    assert response.status_code == 422


def test_missing_amenity_name(client):
    response = client.post(
        "/api/v1/branch-amenities/",
        json={
            "branch_id": 406,
            "is_available": True
        }
    )

    assert response.status_code == 422


def test_invalid_amenity_name(client):
    response = client.post(
        "/api/v1/branch-amenities/",
        json={
            "branch_id": 407,
            "amenity_name": "",
            "is_available": True
        }
    )

    assert response.status_code == 422


def test_get_non_existing_branch_amenities(client):
    response = client.get("/api/v1/branch-amenities/9999")

    assert response.status_code == 200
    assert response.json() == []
