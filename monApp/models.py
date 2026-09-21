from .app import db


class Auteur(db.Model):
    idA = db.Column(db.Integer, primary_key=True)
    Nom = db.Column(db.String(100))

    def __init__(self, Nom):
        self.Nom = Nom

    def get_nom(self):
        return self.Nom

    def set_nom(self, Nom):
        self.Nom = Nom

    def get_idA(self):
        return self.idA

    def set_idA(self, idA):
        self.idA = idA

    def __repr__(self):
        return "<Auteur (%d) %s>" % (self.idA, self.Nom)
