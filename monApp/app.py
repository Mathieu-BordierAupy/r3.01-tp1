from flask import Flask
from flask_bootstrap5 import Bootstrap
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
app = Flask(__name__)

Bootstrap(app)
app.config.from_object("config.ProductionConfig")
db.init_app(app)
