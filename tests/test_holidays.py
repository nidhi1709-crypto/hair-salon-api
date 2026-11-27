
def test_create_holiday(client):
    response = client.post(
        "/api/v1/holidays/",
        json={
            "branch_id": 301,
            "holiday_date": "2026-12-25",
            "reason": "Christmas"
        }
    )
    assert response.status_code == 201
    assert response.json()["branch_id"] == 301
    assert response.json()["reason"] == "Christmas"


def test_get_branch_holidays(client):
    client.post(
        "/api/v1/holidays/",
        json={
            "branch_id": 302,
            "holiday_date": "2026-12-25",
            "reason": "Christmas"
        }
    )

    response = client.get("/api/v1/holidays/302")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_update_holiday(client):
    created = client.post(
        "/api/v1/holidays/",
        json={
            "branch_id": 303,
            "holiday_date": "2026-12-25",
            "reason": "Old Holiday"
        }
    )

    holiday_id = created.json()["id"]

    response = client.put(
        f"/api/v1/holidays/{holiday_id}",
        json={"reason": "Christmas Holiday"}
    )

    assert response.status_code == 200
    assert response.json()["reason"] == "Christmas Holiday"


def test_delete_holiday(client):
    created = client.post(
        "/api/v1/holidays/",
        json={
            "branch_id": 304,
            "holiday_date": "2026-12-25",
            "reason": "Christmas"
        }
    )

    holiday_id = created.json()["id"]

    response = client.delete(f"/api/v1/holidays/{holiday_id}")
    assert response.status_code == 204


def test_duplicate_holiday(client):
    holiday_data = {
        "branch_id": 305,
        "holiday_date": "2026-12-25",
        "reason": "Christmas"
    }

    client.post("/api/v1/holidays/", json=holiday_data)
    response = client.post("/api/v1/holidays/", json=holiday_data)

    assert response.status_code == 409


def test_invalid_branch_id(client):
    response = client.post(
        "/api/v1/holidays/",
        json={
            "branch_id": -1,
            "holiday_date": "2026-12-25",
            "reason": "Christmas"
        }
    )
    assert response.status_code == 422


def test_missing_holiday_date(client):
    response = client.post(
        "/api/v1/holidays/",
        json={
            "branch_id": 306,
            "reason": "Christmas"
        }
    )
    assert response.status_code == 422


def test_invalid_holiday_date(client):
    response = client.post(
        "/api/v1/holidays/",
        json={
            "branch_id": 307,
            "holiday_date": "invalid-date",
            "reason": "Christmas"
        }
    )
    assert response.status_code == 422


def test_get_non_existing_branch_holidays(client):
    response = client.get("/api/v1/holidays/9999")

    assert response.status_code == 200
    assert response.json() == []
