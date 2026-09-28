from flask import render_template

from .app import app


@app.route('/')
@app.route('/index/')
def index():
    return render_template("index.html", title="R3.01 Dev Web avec Flask", name="Cricri")

@app.route('/about')
def about():
     return render_template("about.html", title="Contact")

 
@app.route('/contact')
def contact():
    return render_template("contact.html", title="Contact")

if __name__ == "__main__":
    app.run()
