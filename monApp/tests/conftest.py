from collections.abc import Generator

import pytest
from flask.app import Flask
from flask.testing import FlaskClient, FlaskCliRunner

from monApp import create_app
from monApp.app import db
from monApp.models import Auteur


@pytest.fixture
def testapp() -> Generator[Flask]:
    app = create_app("config.TestingConfig")
    with app.app_context():
        db.create_all()  # creation de la structure de la base de données
        auteur = Auteur(Nom="Victor Hugo")
        auteur.set_idA(1)

        db.session.add(auteur)
        db.session.flush()
        db.session.commit()  # ajout de l’auteur Victor Hugo
        yield app
    with app.app_context():
        db.drop_all()


@pytest.fixture
def client(testapp: Flask) -> FlaskClient:
    return testapp.test_client()


@pytest.fixture
def runner(testapp: Flask) -> FlaskCliRunner:
    return testapp.test_cli_runner()
