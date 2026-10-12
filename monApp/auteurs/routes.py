from flask import render_template

from monApp.app import db
from monApp.auteurs.forms import FormAuteur
from monApp.models import Auteur

from . import auteurs_bp


@auteurs_bp.route("/auteurs/")
def getAuteurs():
    lesAuteurs = Auteur.query.all()
    return render_template(
        "auteurs_list.html", title="R3.01 Dev Web avec Flask", auteurs=lesAuteurs
    )


@auteurs_bp.route("/auteurs/<int:idA>")
def getAuteurById(idA: int):
    pass


@auteurs_bp.route("/auteurs/<idA>/update/")
def updateAuteur(idA):
    unAuteur = db.session.get(Auteur, idA)
    unForm = FormAuteur(idA=unAuteur.idA, Nom=unAuteur.Nom)
    return render_template(
        "auteur_update.html", selectedAuteur=unAuteur, updateForm=unForm
    )
