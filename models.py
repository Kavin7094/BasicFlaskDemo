from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Toy(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    color = db.Column(db.String(20))
    price = db.Column(db.Float)   # new field
