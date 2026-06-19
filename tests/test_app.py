import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app(testing=True)
    with app.test_client() as client:
        yield client


def test_home_page_returns_200(client) -> None:
    response = client.get("/")
    assert response.status_code == 200


def test_home_page_contains_title(client) -> None:
    response = client.get("/")
    assert b"Foundation Demo" in response.data


def test_home_page_contains_nav(client) -> None:
    response = client.get("/")
    assert b"About" in response.data


def test_about_page_returns_200(client) -> None:
    response = client.get("/about")
    assert response.status_code == 200


def test_about_page_contains_title(client) -> None:
    response = client.get("/about")
    assert b"About" in response.data


def test_about_page_contains_nav(client) -> None:
    response = client.get("/about")
    assert b"Home" in response.data


def test_unknown_route_returns_404(client) -> None:
    response = client.get("/nonexistent")
    assert response.status_code == 404


def test_bootstrap_css_linked_on_home(client) -> None:
    response = client.get("/")
    assert b"bootstrap" in response.data.lower()


def test_bootstrap_css_linked_on_about(client) -> None:
    response = client.get("/about")
    assert b"bootstrap" in response.data.lower()
