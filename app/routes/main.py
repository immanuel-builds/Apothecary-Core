from flask import Blueprint, render_template
from flask_login import login_required

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/loading')
def loading():
    return render_template('loading.html')

@main.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

@main.route('/settings')
@login_required
def settings():
    return render_template('settings.html')

@main.route('/analyzer')
@login_required
def analyze():
    return render_template('analyzer.html')

@main.route('/clinical')
@login_required
def clinical():
    return render_template('clinical.html')

@main.route('/simulation')
@login_required
def simulation():
    return render_template('simulation.html')

@main.route('/journal')
@login_required
def journal():
    return render_template('journal.html')

@main.route('/builder')
@login_required
def builder():
    return render_template('builder.html')

@main.route('/learn')
@login_required
def learn():
    return render_template('learn.html')
