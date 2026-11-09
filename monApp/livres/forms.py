from flask_wtf import FlaskForm
from wtforms import DecimalField, HiddenField, StringField
from wtforms.validators import DataRequired
from wtforms_sqlalchemy.fields import QuerySelectField

from monApp.models import Auteur


class FormLivre(FlaskForm):
    idL = HiddenField("idL")
    Titre = StringField("Titre", validators=[DataRequired()])
    Prix = DecimalField("Prix", validators=[DataRequired()])
    Url = StringField("Url Amazon")
    Img = StringField("Premiere de couverture")
    auteur = StringField("Auteur associé", validators=[DataRequired()])
