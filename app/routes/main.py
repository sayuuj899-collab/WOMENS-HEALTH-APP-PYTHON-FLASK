from flask import Blueprint, render_template, redirect, url_for, request, jsonify
from flask_login import login_required, current_user
from app.models import db, Cycle, Symptom, Pregnancy, Prediction, Appointment
from app.utils import calculate_cycle_predictions, get_current_cycle_phase, calculate_pregnancy_details, generate_health_insights
from datetime import datetime, timedelta

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Landing page"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('index.html')


@main_bp.route('/dashboard')
@login_required
def dashboard():
    """Main dashboard - adapts to pregnancy mode"""
    
    # Calculate predictions
    prediction = calculate_cycle_predictions(current_user)
    
    # Get health insights
    insights = generate_health_insights(current_user)
    
    # Pregnancy mode
    pregnancy_data = None
    if current_user.pregnancy_mode:
        pregnancy = Pregnancy.query.filter_by(user_id=current_user.id, is_active=True).first()
        if pregnancy:
            pregnancy_data = calculate_pregnancy_details(pregnancy)
    
    # Get cycle phase info
    phase_info = None
    if prediction and not current_user.pregnancy_mode:
        phase_info = get_current_cycle_phase(current_user, prediction)
    
    # Recent cycles
    recent_cycles = Cycle.query.filter_by(user_id=current_user.id).order_by(Cycle.start_date.desc()).limit(3).all()
    
    # Recent symptoms
    recent_symptoms = Symptom.query.filter_by(user_id=current_user.id).order_by(Symptom.date.desc()).limit(7).all()
    
    # Upcoming appointments
    upcoming_appointments = Appointment.query.filter(
        Appointment.user_id == current_user.id,
        Appointment.appointment_date >= datetime.now()
    ).order_by(Appointment.appointment_date).limit(3).all()
    
    # Calculate days until next period
    days_until_period = None
    if prediction and prediction.predicted_next_period and not current_user.pregnancy_mode:
        days_until_period = (prediction.predicted_next_period - datetime.now().date()).days
    
    return render_template('dashboard.html',
                         prediction=prediction,
                         phase_info=phase_info,
                         pregnancy_data=pregnancy_data,
                         recent_cycles=recent_cycles,
                         recent_symptoms=recent_symptoms,
                         upcoming_appointments=upcoming_appointments,
                         insights=insights,
                         days_until_period=days_until_period)


@main_bp.route('/profile')
@login_required
def profile():
    """User profile page"""
    total_cycles = Cycle.query.filter_by(user_id=current_user.id).count()
    total_symptoms = Symptom.query.filter_by(user_id=current_user.id).count()
    return render_template('profile.html', 
                         total_cycles=total_cycles,
                         total_symptoms=total_symptoms)


@main_bp.route('/toggle-pregnancy-mode', methods=['POST'])
@login_required
def toggle_pregnancy_mode():
    """Toggle pregnancy mode on/off"""
    current_user.pregnancy_mode = not current_user.pregnancy_mode
    db.session.commit()
    
    return jsonify({
        'success': True,
        'pregnancy_mode': current_user.pregnancy_mode
    })


@main_bp.route('/toggle-dark-mode', methods=['POST'])
@login_required
def toggle_dark_mode():
    """Toggle dark mode preference"""
    current_user.dark_mode = not current_user.dark_mode
    db.session.commit()
    
    return jsonify({
        'success': True,
        'dark_mode': current_user.dark_mode
    })
