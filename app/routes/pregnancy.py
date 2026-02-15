from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.models import db, Pregnancy, WeeklyLog, Appointment
from app.forms import PregnancyForm, WeeklyLogForm, AppointmentForm
from app.utils import calculate_pregnancy_details
from datetime import datetime, timedelta

pregnancy_bp = Blueprint('pregnancy', __name__)

@pregnancy_bp.route('/')
@login_required
def index():
    """Pregnancy tracking main page"""
    pregnancy = Pregnancy.query.filter_by(user_id=current_user.id, is_active=True).first()
    
    if not pregnancy:
        return render_template('pregnancy/setup.html')
    
    pregnancy_data = calculate_pregnancy_details(pregnancy)
    weekly_logs = WeeklyLog.query.filter_by(
        user_id=current_user.id,
        pregnancy_id=pregnancy.id
    ).order_by(WeeklyLog.week_number.desc()).limit(10).all()
    
    return render_template('pregnancy/index.html', 
                         pregnancy=pregnancy,
                         pregnancy_data=pregnancy_data,
                         weekly_logs=weekly_logs)


@pregnancy_bp.route('/setup', methods=['GET', 'POST'])
@login_required
def setup():
    """Initialize pregnancy tracking"""
    # Check if already has active pregnancy
    existing = Pregnancy.query.filter_by(user_id=current_user.id, is_active=True).first()
    if existing:
        flash('You already have an active pregnancy tracker.', 'info')
        return redirect(url_for('pregnancy.index'))
    
    form = PregnancyForm()
    
    if form.validate_on_submit():
        # Calculate due date (LMP + 280 days)
        lmp = form.lmp_date.data
        due_date = lmp + timedelta(days=280)
        
        pregnancy = Pregnancy(
            user_id=current_user.id,
            lmp_date=lmp,
            due_date=due_date,
            is_active=True,
            notes=form.notes.data
        )
        
        db.session.add(pregnancy)
        
        # Enable pregnancy mode
        current_user.pregnancy_mode = True
        
        db.session.commit()
        
        # Calculate initial details
        calculate_pregnancy_details(pregnancy)
        
        flash('Pregnancy tracker initialized! Congratulations! 🎉', 'success')
        return redirect(url_for('pregnancy.index'))
    
    return render_template('pregnancy/setup.html', form=form)


@pregnancy_bp.route('/weekly-log/add', methods=['GET', 'POST'])
@login_required
def add_log():
    """Add weekly pregnancy log"""
    pregnancy = Pregnancy.query.filter_by(user_id=current_user.id, is_active=True).first()
    
    if not pregnancy:
        flash('Please set up pregnancy tracking first.', 'warning')
        return redirect(url_for('pregnancy.setup'))
    
    form = WeeklyLogForm()
    
    # Pre-fill with current week and today's date
    if request.method == 'GET':
        pregnancy_data = calculate_pregnancy_details(pregnancy)
        form.week_number.data = pregnancy_data['current_week']
        form.log_date.data = datetime.now().date()
    
    if form.validate_on_submit():
        log = WeeklyLog(
            user_id=current_user.id,
            pregnancy_id=pregnancy.id,
            week_number=form.week_number.data,
            log_date=form.log_date.data,
            weight=form.weight.data,
            blood_pressure_systolic=form.blood_pressure_systolic.data,
            blood_pressure_diastolic=form.blood_pressure_diastolic.data,
            nausea=form.nausea.data,
            fatigue=form.fatigue.data,
            back_pain=form.back_pain.data,
            swelling=form.swelling.data,
            notes=form.notes.data
        )
        
        db.session.add(log)
        db.session.commit()
        
        flash('Weekly log added successfully!', 'success')
        return redirect(url_for('pregnancy.index'))
    
    return render_template('pregnancy/add_log.html', form=form, pregnancy=pregnancy)


@pregnancy_bp.route('/weekly-log/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_log(id):
    """Edit weekly log"""
    log = WeeklyLog.query.get_or_404(id)
    
    # Security check
    if log.user_id != current_user.id:
        flash('Unauthorized access.', 'error')
        return redirect(url_for('pregnancy.index'))
    
    form = WeeklyLogForm(obj=log)
    
    if form.validate_on_submit():
        log.week_number = form.week_number.data
        log.log_date = form.log_date.data
        log.weight = form.weight.data
        log.blood_pressure_systolic = form.blood_pressure_systolic.data
        log.blood_pressure_diastolic = form.blood_pressure_diastolic.data
        log.nausea = form.nausea.data
        log.fatigue = form.fatigue.data
        log.back_pain = form.back_pain.data
        log.swelling = form.swelling.data
        log.notes = form.notes.data
        
        db.session.commit()
        
        flash('Weekly log updated successfully!', 'success')
        return redirect(url_for('pregnancy.index'))
    
    return render_template('pregnancy/edit_log.html', form=form, log=log)


@pregnancy_bp.route('/appointments')
@login_required
def appointments():
    """View appointments"""
    appointments = Appointment.query.filter_by(user_id=current_user.id).order_by(Appointment.appointment_date).all()
    return render_template('pregnancy/appointments.html', appointments=appointments)


@pregnancy_bp.route('/appointment/add', methods=['GET', 'POST'])
@login_required
def add_appointment():
    """Add appointment"""
    form = AppointmentForm()
    
    if form.validate_on_submit():
        appointment = Appointment(
            user_id=current_user.id,
            appointment_date=form.appointment_date.data,
            appointment_type=form.appointment_type.data,
            doctor_name=form.doctor_name.data,
            location=form.location.data,
            notes=form.notes.data
        )
        
        db.session.add(appointment)
        db.session.commit()
        
        flash('Appointment scheduled successfully!', 'success')
        return redirect(url_for('pregnancy.appointments'))
    
    return render_template('pregnancy/add_appointment.html', form=form)


@pregnancy_bp.route('/appointment/delete/<int:id>', methods=['POST'])
@login_required
def delete_appointment(id):
    """Delete appointment"""
    appointment = Appointment.query.get_or_404(id)
    
    # Security check
    if appointment.user_id != current_user.id:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    db.session.delete(appointment)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Appointment deleted successfully'})


@pregnancy_bp.route('/end', methods=['POST'])
@login_required
def end_pregnancy():
    """End active pregnancy tracking"""
    pregnancy = Pregnancy.query.filter_by(user_id=current_user.id, is_active=True).first()
    
    if not pregnancy:
        return jsonify({'success': False, 'message': 'No active pregnancy found'}), 404
    
    pregnancy.is_active = False
    current_user.pregnancy_mode = False
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'Pregnancy tracking ended'})
