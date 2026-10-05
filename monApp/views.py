from flask import render_template, request

from .app import app


@app.route("/")
@app.route("/index/")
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


@app.route("/about")
def about():
    return render_template("about.html", title="Contact")


@app.route("/contact")
def contact():
    return render_template("contact.html", title="Contact")


if __name__ == "__main__":
    app.run()
