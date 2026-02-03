import os
from flask import Flask, request, redirect, render_template
from flask_migrate import Migrate
from models import db, Toy

app = Flask(__name__)

# Use environment variable for safety
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:Kavin_19@localhost:5432/toybox"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

@app.route("/")
def home():
    toys = Toy.query.all()
    return render_template("home.html", toys=toys)

@app.route("/toy", methods=["POST"])
def add_toy():
    name = request.form["name"]
    color = request.form["color"]
    new_toy = Toy(name=name, color=color)
    db.session.add(new_toy)
    db.session.commit()
    return redirect("/")

@app.route("/delete/<int:id>")
def delete_toy(id):
    toy = Toy.query.get(id)
    if toy:
        db.session.delete(toy)
        db.session.commit()
    return redirect("/")

@app.route("/update/<int:id>", methods=["GET", "POST"])
def update_toy(id):
    toy = Toy.query.get(id)
    if request.method == "POST":
        toy.name = request.form["name"]
        toy.color = request.form["color"]
        db.session.commit()
        return redirect("/")
    return render_template("update.html", toy=toy)

if __name__ == "__main__":
    app.run(debug=True)
