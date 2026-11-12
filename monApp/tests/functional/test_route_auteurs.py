from flask.testing import FlaskClient

from monApp.app import db
from monApp.models import Auteur


def test_index(client: FlaskClient):
    response = client.get("/auteurs")
    assert response.status_code == 308
    response = client.get("/auteurs/")
    assert response.status_code == 200

    assert b"Liste des auteurs" in response.data
    assert "MaBibliothèque".encode() in response.data


def test_viewauteurs(client: FlaskClient):
    response = client.get("/auteurs/1/")
    assert response.status_code == 200
    assert b"Victor Hugo" in response.data

    response = client.get("/auteurs/0/")
    assert response.status_code == 404


def test_updateauteurs(client: FlaskClient):
    response = client.get("/auteurs/1/update/")
    assert response.status_code == 200
    assert b"Modification de l'auteur Victor Hugo" in response.data

    response = client.get("/auteurs/0/update/")
    assert response.status_code == 418
    assert b"Auteur not found" in response.data


def test_saveauteurs(testapp, client: FlaskClient):
    response = client.post("/auteur/save/", data={"Nom": "Cricri"})
    assert response.status_code == 404
    assert b"Auteur not found" in response.data

    response = client.post("/auteur/save/", data={"idA": 0, "Nom": "Cricri"})
    assert response.status_code == 404
    assert b"Auteur not found" in response.data

    with testapp.app_context():
        auteur = Auteur(Nom="Ancien Nom")
        db.session.add(auteur)
        db.session.commit()
        idA = auteur.idA

        nbA = Auteur.query.count()
        assert nbA == 2

        response = client.post(
            "/auteur/save/",
            data={"idA": idA, "Nom": "Alexandre Dumas"},
            follow_redirects=True,
        )
        assert response.status_code == 200
        assert f"/auteurs/{idA}/" in response.request.path
        assert b"Alexandre Dumas" in response.data

        auteur: Auteur | None = db.session.get(Auteur, idA)
        assert auteur is not None
        assert auteur.Nom == "Alexandre Dumas"
