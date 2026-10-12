def test_index(client):
    response = client.get("/livres")
    assert response.status_code == 308
    response = client.get("/livres/")
    assert response.status_code == 200

    assert b"Liste des livres" in response.data
    assert "MaBibliothèque".encode() in response.data
