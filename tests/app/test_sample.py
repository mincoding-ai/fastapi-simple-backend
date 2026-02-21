from fastapi.testclient import TestClient
from app.main import app, square_number

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}


def test_square_function():
    assert square_number(4) == 16
    assert square_number(-3) == 9


def test_square_endpoint():
    response = client.get("/square/5")
    assert response.status_code == 200
    assert response.json() == {
        "number": 5,
        "square": 25
    }