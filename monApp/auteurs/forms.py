from flask_wtf import FlaskForm
from wtforms import DecimalField, HiddenField, StringField
from wtforms.validators import DataRequired
from wtforms_sqlalchemy.fields import QuerySelectField

from monApp.models import Auteur


class FormAuteur(FlaskForm):
    idA = HiddenField("idA")
    Nom = StringField("Nom", validators=[DataRequired()])
