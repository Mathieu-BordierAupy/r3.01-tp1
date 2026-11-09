from monApp.models import Auteur


def test_index(client):
    response = client.get("/auteurs")
    assert response.status_code == 308
    response = client.get("/auteurs/")
    assert response.status_code == 200

    assert b"Liste des auteurs" in response.data
    assert "MaBibliothèque".encode() in response.data


def test_viewauteurs(client):
    auteur = Auteur.query.first()
    response = client.get(f"/auteurs/{auteur.idA}/")
    assert response.status_code == 200
    assert b"Victor Hugo" in response.data


def test_updateauteurs(client):
    auteur = Auteur.query.first()
    response = client.get(f"/auteurs/{auteur.idA}/update/")
    assert response.status_code == 200
    assert b"Modification de l'auteur Victor Hugo" in response.data
