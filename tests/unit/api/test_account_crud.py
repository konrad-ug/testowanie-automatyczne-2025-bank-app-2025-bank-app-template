import pytest
import requests

BASE_URL = "http://127.0.0.1:5000/api/accounts"


@pytest.fixture
def test_account():
    payload = {
        "name": "John",
        "surname": "Doe",
        "pesel": "11111111111"
    }

    r = requests.post(BASE_URL, json=payload)

    yield payload
    requests.delete(f"{BASE_URL}/{payload['pesel']}")

def test_create_account(test_account):
    response = requests.get(f"{BASE_URL}/{test_account['pesel']}")

    assert response.status_code == 200
    data = response.json()

    assert data["name"] == test_account["name"]
    assert data["surname"] == test_account["surname"]


def test_get_account_by_pesel(test_account):
    response = requests.get(f"{BASE_URL}/{test_account['pesel']}")

    assert response.status_code == 200


def test_get_account_not_found():
    response = requests.get(f"{BASE_URL}/99999999999")

    assert response.status_code == 404


def test_update_account(test_account):
    payload = {"name": "Johnny"}

    r = requests.patch(f"{BASE_URL}/{test_account['pesel']}", json=payload)
    assert r.status_code == 200

    check = requests.get(f"{BASE_URL}/{test_account['pesel']}")
    assert check.json()["name"] == "Johnny"


def test_delete_account():
    payload = {
        "name": "Temp",
        "surname": "User",
        "pesel": "22222222222"
    }

    requests.post(BASE_URL, json=payload)

    r = requests.delete(f"{BASE_URL}/{payload['pesel']}")
    assert r.status_code == 200

    check = requests.get(f"{BASE_URL}/{payload['pesel']}")
    assert check.status_code == 404
