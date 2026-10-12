def test_index(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Bienvenu" in response.data

    response = client.get("/index")
    assert response.status_code == 308

    response = client.get("/index/")
    assert response.status_code == 200
    assert b"Bienvenu" in response.data

    response = client.get("/index/?name=titouan")
    assert b"titouan" in response.data
    assert response.status_code == 200
