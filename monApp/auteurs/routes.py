from flask import redirect, render_template, url_for

from monApp.app import db
from monApp.auteurs.forms import FormAuteur
from monApp.models import Auteur

from . import auteurs_bp

title_base = "R3.01 Dev Web avec Flask"


@auteurs_bp.route("/auteurs/")
def getAuteurs():
    lesAuteurs = db.session.query(Auteur).all()
    return render_template("auteurs_list.html", title=title_base, auteurs=lesAuteurs)


@auteurs_bp.route("/auteurs/<int:idA>/")
def viewAuteur(idA: int):
    unAuteur = db.session.get(Auteur, idA)
    if unAuteur is None:
        return "Auteur not found", 404

    unForm = FormAuteur(idA=unAuteur.idA, Nom=unAuteur.Nom)
    return render_template("auteur_view.html", selectedAuteur=unAuteur, viewForm=unForm)


@auteurs_bp.route("/auteurs/<int:idA>/update/")
def updateAuteur(idA: int):
    unAuteur = db.session.get(Auteur, idA)  # db.session.get(Auteur, idA)
    if unAuteur is None:
        return "Auteur not found", 418

    unForm = FormAuteur(idA=unAuteur.idA, Nom=unAuteur.Nom)
    return render_template(
        "auteur_update.html", selectedAuteur=unAuteur, updateForm=unForm
    )


@auteurs_bp.route("/auteur/save/", methods=("POST",))
def saveAuteur():
    updatedAuteur = None
    unForm = FormAuteur()
    # recherche de l'auteur à modifier
    if unForm.idA.data is None:
        return "Auteur not found", 404
    idA = int(unForm.idA.data)
    updatedAuteur = db.session.get(Auteur, idA)
    if updatedAuteur is None:
        return "Auteur not found", 404
    # si les données saisies sont valides pour la mise à jour
    if unForm.validate_on_submit():
        updatedAuteur.Nom = unForm.Nom.data
        db.session.commit()
        return redirect(url_for("auteurs.getAuteurs", idA=updatedAuteur.idA))
    return render_template(
        "auteur_update.html", selectedAuteur=updatedAuteur, updateForm=unForm
    )
