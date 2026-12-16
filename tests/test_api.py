"""Real integration tests (upstream had none)."""
import pytest
from app import create_app
from app.db import db as _db
from flask import jsonify

@pytest.fixture()
def client(tmp_path):
    app = create_app(f"sqlite:///{tmp_path / 't.db'}")
    with app.test_client() as c: yield c
    with app.app_context():
        _db.session.remove(); _db.engine.dispose()

def post(client): return client.post("/api", json={"key": "sample"})

def test_empty(client): assert client.get("/api").get_json() == []
def test_create_read(client):
    iid = post(client).get_json()["id"]
    assert client.get(f"/api/{iid}").status_code == 200
def test_bad_payload(client): assert client.post("/api", json={}).status_code == 422
def test_update_delete(client):
    iid = post(client).get_json()["id"]
    assert client.put(f"/api/{iid}", json={"key": "sample"}).status_code == 200
    assert client.delete(f"/api/{iid}").status_code == 204
    assert client.get(f"/api/{iid}").status_code == 404
def test_pagination(client):
    for _ in range(10): post(client)
    assert client.get("/api/meta/count").get_json()["count"] == 10
    assert len(client.get("/api?limit=3").get_json()) == 3
    assert client.get("/api?limit=0").status_code == 422
