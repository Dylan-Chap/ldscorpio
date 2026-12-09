import pytest
from app import app


@pytest.fixture
def client():
    with app.test_client() as client:
        yield client


def test_index(client):
    response = client.get("/")
    assert response.status_code == 200


def test_ck3_tutorial(client):
    response = client.get("/ck3_tutorial")
    assert response.status_code == 200


def test_legal_notice(client):
    response = client.get("/legal_notice")
    assert response.status_code == 200


def test_privacy(client):
    response = client.get("/privacy")
    assert response.status_code == 200


def test_not_found(client):
    response = client.get("/non_existent_page")
    assert response.status_code == 404


def test_response_data(client):
    response = client.get("/")
    assert b"Salut, moi c'est LDScorpio !" in response.data


def test_css_file(client):
    response = client.get("/static/css/style.css")
    assert response.status_code == 200


def test_cookies_js_file(client):
    response = client.get("/static/js/cookies.js")
    assert response.status_code == 200
