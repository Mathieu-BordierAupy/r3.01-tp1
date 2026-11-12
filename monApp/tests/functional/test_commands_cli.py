from monApp.app import db
from monApp.models import Auteur, Livre


def test_loaddb_command(runner, testapp):
    file = "monApp/data/data.yml"

    with testapp.app_context():
        db.drop_all()
        result = runner.invoke(args=["loaddb", file])
        assert result.exit_code == 0

        nbA = db.session.query(Auteur).count()
        assert nbA == 69
        nbL = db.session.query(Livre).count()
        assert nbL == 100
