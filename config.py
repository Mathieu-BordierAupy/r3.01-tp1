import os

from dotenv import dotenv_values

basedir = os.path.abspath(os.path.dirname(__file__))
config = dotenv_values(".env")

SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(basedir, 'monApp.db')}"

SECRET_KEY = config["SECRET_KEY"]

ABOUT = "A propos de ce projet!"
