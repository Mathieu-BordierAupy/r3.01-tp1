from monApp.app import db
from monApp.models import Auteur, Livre


def test_loaddb_command(runner, testapp):
    db.drop_all()
    file = "monApp/data/data.yml"
    result = runner.invoke(args=["loaddb", file])

    assert result.exit_code == 0

    with testapp.app_context():
        nbA = db.session.query(Auteur).count()
        assert nbA == 69
        nbL = db.session.query(Livre).count()
        assert nbL == 100
