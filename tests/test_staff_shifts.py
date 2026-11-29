
def staff_shift_payload():
    return {
        "branch_id": 1,
        "staff_id": 101,
        "shift_date": "2026-12-01",
        "start_time": "09:00:00",
        "end_time": "18:00:00",
        "break_start": "13:00:00",
        "break_end": "14:00:00",
        "notes": "Regular day shift"
    }


def test_create_staff_shift(client):
    response = client.post(
        "/api/v1/staff-shifts/",
        json=staff_shift_payload()
    )

    assert response.status_code == 201
    assert response.json()["staff_id"] == 101


def test_get_all_staff_shifts(client):
    client.post(
        "/api/v1/staff-shifts/",
        json=staff_shift_payload()
    )

    response = client.get("/api/v1/staff-shifts/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_staff_shift_by_id(client):
    create_response = client.post(
        "/api/v1/staff-shifts/",
        json=staff_shift_payload()
    )

    shift_id = create_response.json()["id"]

    response = client.get(
        f"/api/v1/staff-shifts/{shift_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == shift_id


def test_update_staff_shift(client):
    create_response = client.post(
        "/api/v1/staff-shifts/",
        json=staff_shift_payload()
    )

    shift_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/staff-shifts/{shift_id}",
        json={
            "start_time": "10:00:00",
            "end_time": "19:00:00"
        }
    )

    assert response.status_code == 200
    assert response.json()["start_time"] == "10:00:00"


def test_duplicate_staff_shift(client):
    first_response = client.post(
        "/api/v1/staff-shifts/",
        json=staff_shift_payload()
    )

    second_response = client.post(
        "/api/v1/staff-shifts/",
        json=staff_shift_payload()
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_invalid_shift_time(client):
    payload = staff_shift_payload()
    payload["start_time"] = "18:00:00"
    payload["end_time"] = "09:00:00"

    response = client.post(
        "/api/v1/staff-shifts/",
        json=payload
    )

    assert response.status_code == 422


def test_invalid_break_time(client):
    payload = staff_shift_payload()
    payload["break_start"] = "08:00:00"
    payload["break_end"] = "09:00:00"

    response = client.post(
        "/api/v1/staff-shifts/",
        json=payload
    )

    assert response.status_code == 422


def test_delete_staff_shift(client):
    create_response = client.post(
        "/api/v1/staff-shifts/",
        json=staff_shift_payload()
    )

    shift_id = create_response.json()["id"]

    response = client.delete(
        f"/api/v1/staff-shifts/{shift_id}"
    )

    assert response.status_code == 204


def test_get_deleted_staff_shift(client):
    create_response = client.post(
        "/api/v1/staff-shifts/",
        json=staff_shift_payload()
    )

    shift_id = create_response.json()["id"]

    client.delete(f"/api/v1/staff-shifts/{shift_id}")

    response = client.get(
        f"/api/v1/staff-shifts/{shift_id}"
    )

    assert response.status_code == 404


def test_get_non_existing_staff_shift(client):
    response = client.get("/api/v1/staff-shifts/9999")

    assert response.status_code == 404
