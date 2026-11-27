
def test_create_branch_settings(client):
    response = client.post(
        "/api/v1/branch-settings/",
        json={
            "branch_id": 101,
            "online_booking_enabled": True,
            "slot_interval_minutes": 30,
            "notice_needed_minutes": 60,
            "days_ahead": 30,
            "phone": "9876543210",
            "email": "salon@example.com",
            "city": "Bharuch"
        }
    )

    assert response.status_code == 201
    assert response.json()["branch_id"] == 101
    assert response.json()["city"] == "Bharuch"


def test_get_branch_settings(client):
    client.post(
        "/api/v1/branch-settings/",
        json={"branch_id": 102, "city": "Ankleshwar"}
    )

    response = client.get("/api/v1/branch-settings/102")

    assert response.status_code == 200
    assert response.json()["branch_id"] == 102


def test_update_branch_settings(client):
    client.post(
        "/api/v1/branch-settings/",
        json={"branch_id": 103}
    )

    response = client.put(
        "/api/v1/branch-settings/103",
        json={
            "online_booking_enabled": False,
            "slot_interval_minutes": 45,
            "city": "Bharuch"
        }
    )

    assert response.status_code == 200
    assert response.json()["online_booking_enabled"] is False
    assert response.json()["slot_interval_minutes"] == 45


def test_delete_branch_settings(client):
    client.post(
        "/api/v1/branch-settings/",
        json={"branch_id": 104}
    )

    response = client.delete("/api/v1/branch-settings/104")

    assert response.status_code == 204


def test_get_branch_settings_not_found(client):
    response = client.get("/api/v1/branch-settings/999")

    assert response.status_code == 404


def test_duplicate_branch_settings(client):
    payload = {"branch_id": 105}

    client.post("/api/v1/branch-settings/", json=payload)

    response = client.post("/api/v1/branch-settings/", json=payload)

    assert response.status_code == 409


def test_invalid_branch_settings(client):
    response = client.post(
        "/api/v1/branch-settings/",
        json={
            "branch_id": -1,
            "slot_interval_minutes": 0,
            "days_ahead": 500
        }
    )

    assert response.status_code == 422


def test_invalid_email(client):
    response = client.post(
        "/api/v1/branch-settings/",
        json={
            "branch_id": 106,
            "email": "invalid-email"
        }
    )

    assert response.status_code == 422
