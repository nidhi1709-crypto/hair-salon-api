
def test_create_business_settings(client):
    response = client.post(
        "/api/v1/business-settings/",
        json={
            "gstin": "24ABCDE1234F1Z5",
            "free_cancellation_before_minutes": 60,
            "cancellation_charge_amount": "150.00"
        }
    )

    assert response.status_code == 201
    assert response.json()["gstin"] == "24ABCDE1234F1Z5"
    assert response.json()["free_cancellation_before_minutes"] == 60


def test_get_business_settings(client):
    client.post(
        "/api/v1/business-settings/",
        json={
            "gstin": "24ABCDE1234F1Z5",
            "free_cancellation_before_minutes": 60,
            "cancellation_charge_amount": "150.00"
        }
    )

    response = client.get("/api/v1/business-settings/")

    assert response.status_code == 200
    assert response.json()["free_cancellation_before_minutes"] == 60


def test_update_business_settings(client):
    client.post(
        "/api/v1/business-settings/",
        json={
            "free_cancellation_before_minutes": 60,
            "cancellation_charge_amount": "100.00"
        }
    )

    response = client.put(
        "/api/v1/business-settings/",
        json={
            "free_cancellation_before_minutes": 120,
            "cancellation_charge_amount": "200.00"
        }
    )

    assert response.status_code == 200
    assert response.json()["free_cancellation_before_minutes"] == 120


def test_delete_business_settings(client):
    client.post(
        "/api/v1/business-settings/",
        json={
            "free_cancellation_before_minutes": 60,
            "cancellation_charge_amount": "100.00"
        }
    )

    response = client.delete("/api/v1/business-settings/")

    assert response.status_code == 204


def test_get_business_settings_not_found(client):
    response = client.get("/api/v1/business-settings/")

    assert response.status_code == 404


def test_duplicate_business_settings(client):
    payload = {
        "free_cancellation_before_minutes": 60,
        "cancellation_charge_amount": "100.00"
    }

    client.post("/api/v1/business-settings/", json=payload)

    response = client.post("/api/v1/business-settings/", json=payload)

    assert response.status_code == 409


def test_invalid_business_settings(client):
    response = client.post(
        "/api/v1/business-settings/",
        json={
            "free_cancellation_before_minutes": -10,
            "cancellation_charge_amount": "-50.00"
        }
    )

    assert response.status_code == 422
