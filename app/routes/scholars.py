from flask import Blueprint, render_template, jsonify, request
from app.models.models import Scholar, Journal, db
from flask_login import login_required, current_user

scholars_bp = Blueprint('scholars', __name__)

@scholars_bp.route('/scholars')
@login_required
def index():
    return render_template('scholars.html')

@scholars_bp.route('/api/scholars')
def get_scholars():
    scholars = Scholar.query.all()
    return jsonify([{
        'id': s.id,
        'name': s.name,
        'field': s.field,
        'era': s.era,
        'summary': s.summary,
        'biography': s.biography,
        'contributions': s.contributions,
        'fun_fact': s.fun_fact
    } for s in scholars])

@scholars_bp.route('/history')
@login_required
def history():
    histories = Journal.query.filter_by(user_id=current_user.id).order_by(Journal.timestamp.desc()).all()
    return render_template('history.html', histories=histories)
