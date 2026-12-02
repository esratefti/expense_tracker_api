
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def get_token():
    client.post(
        "/auth/register",
        json={
            "username": "efti_test",
            "email": "efti_test@example.com",
            "password": "mypassword123"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "username": "efti_test",
            "password": "mypassword123"
        }
    )

    assert response.status_code == 200, f"Login failed: {response.text}"

    return response.json()["access_token"]


# 1. Get All Transactions
def test_get_transactions():
    token = get_token()

    response = client.get(
        "/transactions/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# 2. Get Specific Transaction
def test_get_specific_transaction():
    token = get_token()

    create_response = client.post(
        "/transactions/",
        json={
            "title": "Test Lunch",
            "amount": 250,
            "type": "expense",
            "category": "Food",
            "date": "2026-12-01"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert create_response.status_code == 200
    transaction_id = create_response.json()["id"]

    response = client.get(
        f"/transactions/{transaction_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["id"] == transaction_id


# 3. Create Transaction
def test_create_transaction():
    token = get_token()

    response = client.post(
        "/transactions/",
        json={
            "title": "Shopping",
            "amount": 500,
            "type": "expense",
            "category": "Shopping",
            "date": "2026-12-01"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Shopping"
    assert response.json()["amount"] == 500


# 4. Update Transaction
def test_update_transaction():
    token = get_token()

    create_response = client.post(
        "/transactions/",
        json={
            "title": "Old Title",
            "amount": 100,
            "type": "expense",
            "category": "Food",
            "date": "2026-12-01"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert create_response.status_code == 200
    transaction_id = create_response.json()["id"]

    response = client.put(
        f"/transactions/{transaction_id}",
        json={"title": "Updated Title"},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"


# 5. Delete Transaction
def test_delete_transaction():
    token = get_token()

    create_response = client.post(
        "/transactions/",
        json={
            "title": "Delete Test",
            "amount": 200,
            "type": "expense",
            "category": "Food",
            "date": "2026-12-01"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert create_response.status_code == 200
    transaction_id = create_response.json()["id"]

    response = client.delete(
        f"/transactions/{transaction_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Transaction deleted successfully"
