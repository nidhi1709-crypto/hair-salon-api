
def leave_request_payload():
    return {
        "branch_id": 1,
        "staff_id": 103,
        "leave_type": "casual",
        "start_date": "2026-12-05",
        "end_date": "2026-12-06",
        "reason": "Personal work"
    }


def test_create_leave_request(client):
    response = client.post(
        "/api/v1/leave-requests/",
        json=leave_request_payload()
    )

    assert response.status_code == 201
    assert response.json()["staff_id"] == 103
    assert response.json()["status"] == "pending"


def test_get_all_leave_requests(client):
    client.post(
        "/api/v1/leave-requests/",
        json=leave_request_payload()
    )

    response = client.get("/api/v1/leave-requests/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_leave_request_by_id(client):
    create_response = client.post(
        "/api/v1/leave-requests/",
        json=leave_request_payload()
    )

    leave_id = create_response.json()["id"]

    response = client.get(
        f"/api/v1/leave-requests/{leave_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == leave_id


def test_update_leave_request(client):
    create_response = client.post(
        "/api/v1/leave-requests/",
        json=leave_request_payload()
    )

    leave_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/leave-requests/{leave_id}",
        json={
            "status": "approved",
            "admin_comment": "Leave approved"
        }
    )

    assert response.status_code == 200
    assert response.json()["status"] == "approved"


def test_invalid_leave_type(client):
    payload = leave_request_payload()
    payload["leave_type"] = "invalid"

    response = client.post(
        "/api/v1/leave-requests/",
        json=payload
    )

    assert response.status_code == 422


def test_invalid_leave_status(client):
    create_response = client.post(
        "/api/v1/leave-requests/",
        json=leave_request_payload()
    )

    leave_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/leave-requests/{leave_id}",
        json={"status": "invalid"}
    )

    assert response.status_code == 422


def test_invalid_leave_dates(client):
    payload = leave_request_payload()
    payload["start_date"] = "2026-12-10"
    payload["end_date"] = "2026-12-05"

    response = client.post(
        "/api/v1/leave-requests/",
        json=payload
    )

    assert response.status_code == 422


def test_missing_leave_reason(client):
    payload = leave_request_payload()
    payload["reason"] = ""

    response = client.post(
        "/api/v1/leave-requests/",
        json=payload
    )

    assert response.status_code == 422


def test_delete_leave_request(client):
    create_response = client.post(
        "/api/v1/leave-requests/",
        json=leave_request_payload()
    )

    leave_id = create_response.json()["id"]

    response = client.delete(
        f"/api/v1/leave-requests/{leave_id}"
    )

    assert response.status_code == 204


def test_get_non_existing_leave_request(client):
    response = client.get(
        "/api/v1/leave-requests/9999"
    )

    assert response.status_code == 404
