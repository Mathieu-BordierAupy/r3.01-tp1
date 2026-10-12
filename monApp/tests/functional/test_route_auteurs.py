def test_index(client):
    response = client.get("/auteurs")
    assert response.status_code == 308
    response = client.get("/auteurs/")
    assert response.status_code == 200

    assert b"Liste des auteurs" in response.data
    assert "MaBibliothèque".encode() in response.data
