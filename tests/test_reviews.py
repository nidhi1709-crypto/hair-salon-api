
def review_payload(appointment_id=501):
    return {
        "branch_id": 1,
        "customer_id": 201,
        "staff_id": 101,
        "appointment_id": appointment_id,
        "rating": 5,
        "review_text": "Excellent service and friendly staff"
    }


def test_create_review(client):
    response = client.post(
        "/api/v1/reviews/",
        json=review_payload()
    )

    assert response.status_code == 201
    assert response.json()["rating"] == 5
    assert response.json()["status"] == "pending"


def test_get_all_reviews(client):
    client.post(
        "/api/v1/reviews/",
        json=review_payload()
    )

    response = client.get("/api/v1/reviews/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_review_by_id(client):
    create_response = client.post(
        "/api/v1/reviews/",
        json=review_payload()
    )

    review_id = create_response.json()["id"]

    response = client.get(
        f"/api/v1/reviews/{review_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == review_id


def test_update_review(client):
    create_response = client.post(
        "/api/v1/reviews/",
        json=review_payload()
    )

    review_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/reviews/{review_id}",
        json={
            "rating": 4,
            "review_text": "Good service",
            "status": "published"
        }
    )

    assert response.status_code == 200
    assert response.json()["rating"] == 4
    assert response.json()["status"] == "published"


def test_duplicate_review(client):
    first_response = client.post(
        "/api/v1/reviews/",
        json=review_payload()
    )

    second_response = client.post(
        "/api/v1/reviews/",
        json=review_payload()
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_invalid_rating(client):
    payload = review_payload()
    payload["rating"] = 6

    response = client.post(
        "/api/v1/reviews/",
        json=payload
    )

    assert response.status_code == 422


def test_invalid_review_status(client):
    create_response = client.post(
        "/api/v1/reviews/",
        json=review_payload()
    )

    review_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/reviews/{review_id}",
        json={"status": "invalid"}
    )

    assert response.status_code == 422


def test_delete_review(client):
    create_response = client.post(
        "/api/v1/reviews/",
        json=review_payload()
    )

    review_id = create_response.json()["id"]

    response = client.delete(
        f"/api/v1/reviews/{review_id}"
    )

    assert response.status_code == 204


def test_get_deleted_review(client):
    create_response = client.post(
        "/api/v1/reviews/",
        json=review_payload()
    )

    review_id = create_response.json()["id"]

    client.delete(f"/api/v1/reviews/{review_id}")

    response = client.get(
        f"/api/v1/reviews/{review_id}"
    )

    assert response.status_code == 404


def test_get_non_existing_review(client):
    response = client.get("/api/v1/reviews/9999")

    assert response.status_code == 404
