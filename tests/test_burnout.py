def test_get_burnout_score(client):
    response = client.get("/api/v1/burnout/1")
    assert response.status_code == 200
    assert "score" in response.json()
