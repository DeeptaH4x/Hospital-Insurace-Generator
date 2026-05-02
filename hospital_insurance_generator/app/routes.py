from flask import Blueprint, render_template, request, redirect, url_for
from .database import Patient
from . import db
import os

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template("index.html")

@main.route('/claim', methods=['GET', 'POST'])
def claim():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        ailment = request.form['ailment']
        aadhar = request.form['aadhar']
        insurance_id = request.form['insurance_id']
        hospital = request.form['hospital']
        file = request.files['documents']  # ✅ corrected from 'document' to 'documents'

        # Save file to static/docs
        file_path = os.path.join('app/static/docs', file.filename)
        file.save(file_path)

        # Create new Patient object
        new_patient = Patient(
            name=name,
            age=age,
            ailment=ailment,
            aadhar=aadhar,
            insurance_id=insurance_id,
            hospital=hospital,
            documents=file_path
        )

        db.session.add(new_patient)
        db.session.commit()

        return redirect(url_for('main.status', aadhar=aadhar))

    return render_template("claim_form.html")

@main.route('/status/<aadhar>')
def status(aadhar):
    patient = Patient.query.filter_by(aadhar=aadhar).first()
    return render_template("status.html", patient=patient)

@main.route('/dashboard')
def dashboard():
    patients = Patient.query.all()
    return render_template("dashboard.html", patients=patients)
