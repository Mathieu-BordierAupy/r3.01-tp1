from flask import Flask

from monApp.auteurs import auteurs_bp
from monApp.livres import livres_bp
from monApp.menu import menu_bp

from .app import db


def create_app(config_class="config.ProductionConfig"):
    app = Flask(__name__)
    # Confg options - Make sure you created a 'config.py' file.
    app.config.from_object(config_class)
    # To get one variable, tape app.config['MY_VARIABLE']
    # Initialisation des extensions
    db.init_app(app)
    # Enregistrement des blueprints
    app.register_blueprint(livres_bp)
    app.register_blueprint(auteurs_bp)
    app.register_blueprint(menu_bp)
    # Enregistrement des commandes personnalisées
    from .commands import register_commands

    register_commands(app)
    from flask_bootstrap5 import Bootstrap

    Bootstrap(app)
    return app
