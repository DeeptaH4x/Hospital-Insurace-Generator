from flask_sqlalchemy import SQLAlchemy # type: ignore

db = SQLAlchemy()

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    ailment = db.Column(db.String(100))
    aadhar = db.Column(db.String(12), unique=True)
    insurance_id = db.Column(db.String(20))
    hospital = db.Column(db.String(100))
    documents = db.Column(db.String(200))
    claim_status = db.Column(db.String(20), default='Pending')
