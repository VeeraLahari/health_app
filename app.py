from flask import Flask, render_template, request, redirect, url_for
from models import db, Patient
from ml_model import predict_health

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///patients.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    patients = Patient.query.all()
    return render_template('index.html', patients=patients)

@app.route('/add', methods=['POST'])
def add_patient():
    name = request.form['name']
    dob = request.form['dob']
    email = request.form['email']
    glucose = float(request.form['glucose'])
    haemoglobin = float(request.form['haemoglobin'])
    cholesterol = float(request.form['cholesterol'])

    remarks = predict_health(glucose, haemoglobin, cholesterol)

    patient = Patient(name=name, dob=dob, email=email,
                      glucose=glucose, haemoglobin=haemoglobin,
                      cholesterol=cholesterol, remarks=remarks)
    db.session.add(patient)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete_patient(id):
    patient = Patient.query.get(id)
    db.session.delete(patient)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run()   # 👈 removed debug=True
