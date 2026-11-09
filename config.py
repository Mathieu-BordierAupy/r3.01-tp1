import os

from dotenv import dotenv_values

basedir = os.path.abspath(os.path.dirname(__file__))
env = dotenv_values(".env")


class Config:
    SECRET_KEY = env["SECRET_KEY"]
    ABOUT = "A propos de ce projet"
    CONTACT = "Contactez-nous"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    BOOTSTRAP_SERVE_LOCAL = True


class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(basedir, "monApp.db")


class TestingConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
