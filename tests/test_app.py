from app import app


def test_index():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["message"] == "Hello World"


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_sum():
    client = app.test_client()
    response = client.get("/sum/5/10")

    assert response.status_code == 200
    assert response.json["result"] == 15