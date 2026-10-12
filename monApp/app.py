from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bootstrap5 import Bootstrap

db = SQLAlchemy()
app = Flask(__name__)

Bootstrap(app)
app.config.from_object("config")
db.init_app(app)
