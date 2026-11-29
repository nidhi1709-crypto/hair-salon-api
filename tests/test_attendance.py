
def attendance_payload():
    return {
        "branch_id": 1,
        "staff_id": 102,
        "attendance_date": "2026-12-02",
        "check_in": "09:00:00",
        "check_out": "18:00:00",
        "status": "present",
        "notes": "Regular attendance"
    }


def test_create_attendance(client):
    response = client.post(
        "/api/v1/attendance/",
        json=attendance_payload()
    )

    assert response.status_code == 201
    assert response.json()["staff_id"] == 102
    assert response.json()["status"] == "present"


def test_get_all_attendance(client):
    client.post(
        "/api/v1/attendance/",
        json=attendance_payload()
    )

    response = client.get("/api/v1/attendance/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_attendance_by_id(client):
    create_response = client.post(
        "/api/v1/attendance/",
        json=attendance_payload()
    )

    attendance_id = create_response.json()["id"]

    response = client.get(
        f"/api/v1/attendance/{attendance_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == attendance_id


def test_update_attendance(client):
    create_response = client.post(
        "/api/v1/attendance/",
        json=attendance_payload()
    )

    attendance_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/attendance/{attendance_id}",
        json={
            "status": "late",
            "notes": "Arrived late"
        }
    )

    assert response.status_code == 200
    assert response.json()["status"] == "late"


def test_duplicate_attendance(client):
    first_response = client.post(
        "/api/v1/attendance/",
        json=attendance_payload()
    )

    second_response = client.post(
        "/api/v1/attendance/",
        json=attendance_payload()
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_invalid_attendance_status(client):
    payload = attendance_payload()
    payload["status"] = "invalid"

    response = client.post(
        "/api/v1/attendance/",
        json=payload
    )

    assert response.status_code == 422


def test_invalid_check_out_time(client):
    payload = attendance_payload()
    payload["check_in"] = "18:00:00"
    payload["check_out"] = "09:00:00"

    response = client.post(
        "/api/v1/attendance/",
        json=payload
    )

    assert response.status_code == 422


def test_check_out_without_check_in(client):
    payload = attendance_payload()
    payload["check_in"] = None

    response = client.post(
        "/api/v1/attendance/",
        json=payload
    )

    assert response.status_code == 422


def test_delete_attendance(client):
    create_response = client.post(
        "/api/v1/attendance/",
        json=attendance_payload()
    )

    attendance_id = create_response.json()["id"]

    response = client.delete(
        f"/api/v1/attendance/{attendance_id}"
    )

    assert response.status_code == 204


def test_get_non_existing_attendance(client):
    response = client.get("/api/v1/attendance/9999")

    assert response.status_code == 404
