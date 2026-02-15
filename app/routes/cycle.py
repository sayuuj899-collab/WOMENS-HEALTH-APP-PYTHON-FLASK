from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.models import db, Cycle
from app.forms import CycleForm
from app.utils import calculate_cycle_predictions
from datetime import datetime

cycle_bp = Blueprint('cycle', __name__)

@cycle_bp.route('/')
@login_required
def index():
    """Cycle tracking main page"""
    cycles = Cycle.query.filter_by(user_id=current_user.id).order_by(Cycle.start_date.desc()).all()
    prediction = calculate_cycle_predictions(current_user)
    
    return render_template('cycle/index.html', cycles=cycles, prediction=prediction)


@cycle_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add new cycle"""
    form = CycleForm()
    
    if form.validate_on_submit():
        cycle = Cycle(
            user_id=current_user.id,
            start_date=form.start_date.data,
            end_date=form.end_date.data,
            flow_intensity=form.flow_intensity.data,
            notes=form.notes.data
        )
        
        db.session.add(cycle)
        db.session.commit()
        
        # Recalculate predictions
        calculate_cycle_predictions(current_user)
        
        flash('Cycle logged successfully!', 'success')
        return redirect(url_for('cycle.index'))
    
    return render_template('cycle/add.html', form=form)


@cycle_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit(id):
    """Edit existing cycle"""
    cycle = Cycle.query.get_or_404(id)
    
    # Security check
    if cycle.user_id != current_user.id:
        flash('Unauthorized access.', 'error')
        return redirect(url_for('cycle.index'))
    
    form = CycleForm(obj=cycle)
    
    if form.validate_on_submit():
        cycle.start_date = form.start_date.data
        cycle.end_date = form.end_date.data
        cycle.flow_intensity = form.flow_intensity.data
        cycle.notes = form.notes.data
        
        db.session.commit()
        
        # Recalculate predictions
        calculate_cycle_predictions(current_user)
        
        flash('Cycle updated successfully!', 'success')
        return redirect(url_for('cycle.index'))
    
    return render_template('cycle/edit.html', form=form, cycle=cycle)


@cycle_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete(id):
    """Delete cycle"""
    cycle = Cycle.query.get_or_404(id)
    
    # Security check
    if cycle.user_id != current_user.id:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    db.session.delete(cycle)
    db.session.commit()
    
    # Recalculate predictions
    calculate_cycle_predictions(current_user)
    
    return jsonify({'success': True, 'message': 'Cycle deleted successfully'})


@cycle_bp.route('/analytics')
@login_required
def analytics():
    """Cycle analytics page with charts"""
    cycles = Cycle.query.filter_by(user_id=current_user.id).order_by(Cycle.start_date).all()
    prediction = calculate_cycle_predictions(current_user)
    
    # Prepare data for charts
    cycle_data = []
    for i in range(len(cycles) - 1):
        current = cycles[i + 1]
        next_cycle = cycles[i]
        length = (next_cycle.start_date - current.start_date).days
        cycle_data.append({
            'date': current.start_date.strftime('%Y-%m-%d'),
            'length': length
        })
    
    return render_template('cycle/analytics.html', 
                         cycles=cycles, 
                         prediction=prediction,
                         cycle_data=cycle_data)
