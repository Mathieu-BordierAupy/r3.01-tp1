from flask import Flask
from flask_sqlachemy import SQLAchemy

db = SQLAchemy()
app = Flask(__name__)

app.config.from_object("config")
db.init_app(app)
