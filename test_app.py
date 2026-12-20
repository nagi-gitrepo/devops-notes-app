from app import app


def test_health():
    res = app.test_client().get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_add_and_list_notes():
    client = app.test_client()
    res = client.post("/notes", json={"text": "learn devops"})
    assert res.status_code == 201
    notes = client.get("/notes").get_json()
    assert any(n["text"] == "learn devops" for n in notes)


def test_note_needs_text():
    res = app.test_client().post("/notes", json={})
    assert res.status_code == 400
