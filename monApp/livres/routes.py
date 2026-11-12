from flask import render_template

from monApp.app import db
from monApp.models import Livre

from . import livres_bp


@livres_bp.route("/livres/")
def getLivres():
    lesLivres = db.session.query(Livre).all()
    return render_template(
        "livres_list.html", title="R3.01 Dev Web avec Flask", livres=lesLivres
    )
