from pathlib import Path

from fastapi.testclient import TestClient

from app.main import create_app


def make_client(tmp_path: Path) -> TestClient:
    return TestClient(create_app(f"sqlite:///{tmp_path / 'test.db'}"))


def test_health(tmp_path: Path) -> None:
    with make_client(tmp_path) as client:
        response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_root_is_compatible_with_existing_load_balancer_health_check(tmp_path: Path) -> None:
    with make_client(tmp_path) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_product_list(tmp_path: Path) -> None:
    with make_client(tmp_path) as client:
        response = client.get("/products")
    assert response.status_code == 200
    assert len(response.json()) == 3
    assert response.json()[0]["id"] == 1


def test_existing_product_detail_includes_variants(tmp_path: Path) -> None:
    with make_client(tmp_path) as client:
        response = client.get("/products/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Essential Cotton T-Shirt"
    assert len(response.json()["variants"]) == 4


def test_missing_product_returns_404(tmp_path: Path) -> None:
    with make_client(tmp_path) as client:
        response = client.get("/products/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


def test_invalid_product_id_returns_422(tmp_path: Path) -> None:
    with make_client(tmp_path) as client:
        response = client.get("/products/not-a-number")
    assert response.status_code == 422


def test_local_frontend_cors_is_allowed(tmp_path: Path) -> None:
    with make_client(tmp_path) as client:
        response = client.get("/products", headers={"Origin": "http://127.0.0.1:3000"})
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://127.0.0.1:3000"
