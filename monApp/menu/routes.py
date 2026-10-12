from flask import render_template, request

from . import menu_bp


@menu_bp.route("/")
@menu_bp.route("/index/")
def index():
    if len(request.args) == 0:
        return render_template(
            "index.html", title="R3.01 Dev Web avec Flask", name="Cricri"
        )
    else:
        param_name = request.args.get("name")
        return render_template(
            "index.html", title="R3.01 Dev Web avec Flask", name=param_name
        )


@menu_bp.route("/about")
def about():
    return render_template("about.html", title="Contact")


@menu_bp.route("/contact")
def contact():
    return render_template("contact.html", title="Contact")
