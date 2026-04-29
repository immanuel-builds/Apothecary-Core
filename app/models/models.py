from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    role = db.Column(db.String(20), default='guest') # guest, student, professional
    preferences = db.Column(db.Text) # JSON string for user settings
    history = db.relationship('Journal', backref='user', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Substance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text)
    mechanism = db.Column(db.Text)
    half_life = db.Column(db.Float)
    toxicity_level = db.Column(db.Integer)
    primary_organ = db.Column(db.String(50))
    bond_energy = db.Column(db.Float)
    solubility = db.Column(db.String(50))
    molar_mass = db.Column(db.Float)
    bioavailability = db.Column(db.Float)
    shelf_life = db.Column(db.Float) # in months
    degradation_rate = db.Column(db.Float) # % per month
    mechanism_nodes = db.relationship('MechanismNode', backref='substance', lazy=True)

class Interaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    substance_a_id = db.Column(db.Integer, db.ForeignKey('substance.id'), nullable=False)
    substance_b_id = db.Column(db.Integer, db.ForeignKey('substance.id'), nullable=False)
    severity = db.Column(db.String(20))
    risk_score = db.Column(db.Float)
    description = db.Column(db.Text)
    mechanism = db.Column(db.Text)

class Symptom(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)

class SymptomSubstanceMapping(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    symptom_id = db.Column(db.Integer, db.ForeignKey('symptom.id'), nullable=False)
    substance_id = db.Column(db.Integer, db.ForeignKey('substance.id'), nullable=False)
    relevance_score = db.Column(db.Float)

class Scholar(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    field = db.Column(db.String(50)) # Chemistry, Pharmacology, Toxicology
    era = db.Column(db.String(50))
    summary = db.Column(db.String(200))
    biography = db.Column(db.Text)
    contributions = db.Column(db.Text)
    fun_fact = db.Column(db.Text)

class Journal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    action_type = db.Column(db.String(50)) # analysis, simulation, diagnosis
    details = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    tags = db.Column(db.String(200)) # JSON string or comma separated tags for pattern detection

class MechanismNode(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    substance_id = db.Column(db.Integer, db.ForeignKey('substance.id'), nullable=False)
    node_name = db.Column(db.String(100)) # e.g., CYP3A4, COX-2
    node_type = db.Column(db.String(50)) # enzyme, receptor, metabolite
    effect = db.Column(db.String(100)) # inhibition, induction, binding
