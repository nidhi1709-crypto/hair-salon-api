
def test_create_working_hours(client):
    response = client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 201,
            "day_of_week": 1,
            "is_open": True,
            "opening_time": "09:00:00",
            "closing_time": "18:00:00",
            "break_from": "13:00:00",
            "break_to": "14:00:00"
        }
    )

    assert response.status_code == 201
    assert response.json()["branch_id"] == 201
    assert response.json()["day_of_week"] == 1


def test_get_working_hours(client):
    client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 202,
            "day_of_week": 2,
            "opening_time": "10:00:00",
            "closing_time": "19:00:00"
        }
    )

    response = client.get("/api/v1/working-hours/202")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["branch_id"] == 202


def test_update_working_hours(client):
    client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 203,
            "day_of_week": 3,
            "opening_time": "09:00:00",
            "closing_time": "18:00:00"
        }
    )

    response = client.put(
        "/api/v1/working-hours/1",
        json={
            "opening_time": "10:00:00",
            "closing_time": "20:00:00"
        }
    )

    assert response.status_code == 200
    assert response.json()["opening_time"] == "10:00:00"


def test_delete_working_hours(client):
    client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 204,
            "day_of_week": 4,
            "opening_time": "09:00:00",
            "closing_time": "18:00:00"
        }
    )

    response = client.delete("/api/v1/working-hours/1")

    assert response.status_code == 204


def test_duplicate_working_hours(client):
    payload = {
        "branch_id": 205,
        "day_of_week": 1,
        "opening_time": "09:00:00",
        "closing_time": "18:00:00"
    }

    client.post("/api/v1/working-hours/", json=payload)
    response = client.post("/api/v1/working-hours/", json=payload)

    assert response.status_code == 409


def test_invalid_day_of_week(client):
    response = client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 206,
            "day_of_week": 7,
            "opening_time": "09:00:00",
            "closing_time": "18:00:00"
        }
    )

    assert response.status_code == 422


def test_missing_working_times(client):
    response = client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 207,
            "day_of_week": 1,
            "is_open": True
        }
    )

    assert response.status_code == 422


def test_invalid_break_time(client):
    response = client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 208,
            "day_of_week": 1,
            "opening_time": "09:00:00",
            "closing_time": "18:00:00",
            "break_from": "19:00:00",
            "break_to": "19:30:00"
        }
    )

    assert response.status_code == 422


def test_closed_day_without_timings(client):
    response = client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 209,
            "day_of_week": 0,
            "is_open": False
        }
    )

    assert response.status_code == 201
    assert response.json()["is_open"] is False


def test_invalid_closing_time_update(client):
    created = client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 601,
            "day_of_week": 1,
            "is_open": True,
            "opening_time": "09:00:00",
            "closing_time": "18:00:00"
        }
    )

    hours_id = created.json()["id"]

    response = client.put(
        f"/api/v1/working-hours/{hours_id}",
        json={"closing_time": "08:00:00"}
    )

    assert response.status_code == 422


def test_invalid_break_time_update(client):
    created = client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 602,
            "day_of_week": 2,
            "is_open": True,
            "opening_time": "09:00:00",
            "closing_time": "18:00:00",
            "break_from": "13:00:00",
            "break_to": "14:00:00"
        }
    )

    hours_id = created.json()["id"]

    response = client.put(
        f"/api/v1/working-hours/{hours_id}",
        json={"break_from": "19:00:00"}
    )

    assert response.status_code == 422


def test_close_working_day_update(client):
    created = client.post(
        "/api/v1/working-hours/",
        json={
            "branch_id": 603,
            "day_of_week": 3,
            "is_open": True,
            "opening_time": "09:00:00",
            "closing_time": "18:00:00"
        }
    )

    hours_id = created.json()["id"]

    response = client.put(
        f"/api/v1/working-hours/{hours_id}",
        json={"is_open": False}
    )

    assert response.status_code == 200
    assert response.json()["is_open"] is False
    assert response.json()["opening_time"] is None
    assert response.json()["closing_time"] is None
