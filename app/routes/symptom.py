from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.models import db, Symptom
from app.forms import SymptomForm
from datetime import datetime, timedelta

symptom_bp = Blueprint('symptom', __name__)

@symptom_bp.route('/')
@login_required
def index():
    """Symptom tracking main page"""
    symptoms = Symptom.query.filter_by(user_id=current_user.id).order_by(Symptom.date.desc()).limit(30).all()
    return render_template('symptom/index.html', symptoms=symptoms)


@symptom_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add daily symptom log"""
    form = SymptomForm()
    
    # Pre-fill with today's date
    if request.method == 'GET':
        form.date.data = datetime.now().date()
    
    if form.validate_on_submit():
        # Check if symptom already exists for this date
        existing = Symptom.query.filter_by(
            user_id=current_user.id,
            date=form.date.data
        ).first()
        
        if existing:
            flash('Symptom log already exists for this date. Please edit instead.', 'warning')
            return redirect(url_for('symptom.edit', id=existing.id))
        
        symptom = Symptom(
            user_id=current_user.id,
            date=form.date.data,
            mood=form.mood.data,
            cramps=form.cramps.data,
            headache=form.headache.data,
            energy=form.energy.data,
            bloating=form.bloating.data,
            breast_tenderness=form.breast_tenderness.data,
            acne=form.acne.data,
            notes=form.notes.data
        )
        
        db.session.add(symptom)
        db.session.commit()
        
        flash('Symptom logged successfully!', 'success')
        return redirect(url_for('symptom.index'))
    
    return render_template('symptom/add.html', form=form)


@symptom_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    """Edit symptom log"""
    symptom = Symptom.query.get_or_404(id)
    
    # Security check
    if symptom.user_id != current_user.id:
        flash('Unauthorized access.', 'error')
        return redirect(url_for('symptom.index'))
    
    form = SymptomForm(obj=symptom)
    
    if form.validate_on_submit():
        symptom.date = form.date.data
        symptom.mood = form.mood.data
        symptom.cramps = form.cramps.data
        symptom.headache = form.headache.data
        symptom.energy = form.energy.data
        symptom.bloating = form.bloating.data
        symptom.breast_tenderness = form.breast_tenderness.data
        symptom.acne = form.acne.data
        symptom.notes = form.notes.data
        
        db.session.commit()
        
        flash('Symptom updated successfully!', 'success')
        return redirect(url_for('symptom.index'))
    
    return render_template('symptom/edit.html', form=form, symptom=symptom)


@symptom_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    """Delete symptom log"""
    symptom = Symptom.query.get_or_404(id)
    
    # Security check
    if symptom.user_id != current_user.id:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    db.session.delete(symptom)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Symptom deleted successfully'})


@symptom_bp.route('/charts')
@login_required
def charts():
    """Symptom analytics with charts"""
    # Get last 30 days of symptoms
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=30)
    
    symptoms = Symptom.query.filter(
        Symptom.user_id == current_user.id,
        Symptom.date >= start_date,
        Symptom.date <= end_date
    ).order_by(Symptom.date).all()
    
    # Prepare data for charts
    symptom_data = {
        'dates': [],
        'mood': [],
        'cramps': [],
        'headache': [],
        'energy': []
    }
    
    for symptom in symptoms:
        symptom_data['dates'].append(symptom.date.strftime('%Y-%m-%d'))
        symptom_data['mood'].append(symptom.mood if symptom.mood else 0)
        symptom_data['cramps'].append(symptom.cramps if symptom.cramps else 0)
        symptom_data['headache'].append(symptom.headache if symptom.headache else 0)
        symptom_data['energy'].append(symptom.energy if symptom.energy else 0)
    
    return render_template('symptom/charts.html', symptom_data=symptom_data)
