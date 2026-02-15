from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from app.models import db, Cycle, Symptom, Pregnancy, Prediction
from app.utils import calculate_cycle_predictions, calculate_pregnancy_details, generate_health_insights
from datetime import datetime

api_bp = Blueprint('api', __name__)

@api_bp.route('/health', methods=['GET'])
def health():
    """API health check"""
    return jsonify({
        'status': 'healthy',
        'version': '1.0.0',
        'timestamp': datetime.utcnow().isoformat()
    })


@api_bp.route('/user/profile', methods=['GET'])
@login_required
def get_profile():
    """Get user profile"""
    return jsonify({
        'id': current_user.id,
        'username': current_user.username,
        'email': current_user.email,
        'full_name': current_user.full_name,
        'pregnancy_mode': current_user.pregnancy_mode,
        'created_at': current_user.created_at.isoformat()
    })


@api_bp.route('/cycles', methods=['GET'])
@login_required
def get_cycles():
    """Get all cycles"""
    cycles = Cycle.query.filter_by(user_id=current_user.id).order_by(Cycle.start_date.desc()).all()
    
    return jsonify({
        'cycles': [{
            'id': c.id,
            'start_date': c.start_date.isoformat(),
            'end_date': c.end_date.isoformat() if c.end_date else None,
            'cycle_length': c.cycle_length,
            'flow_intensity': c.flow_intensity,
            'notes': c.notes
        } for c in cycles]
    })


@api_bp.route('/cycles', methods=['POST'])
@login_required
def create_cycle():
    """Create new cycle"""
    data = request.get_json()
    
    try:
        start_date = datetime.strptime(data['start_date'], '%Y-%m-%d').date()
        end_date = datetime.strptime(data['end_date'], '%Y-%m-%d').date() if data.get('end_date') else None
        
        cycle = Cycle(
            user_id=current_user.id,
            start_date=start_date,
            end_date=end_date,
            flow_intensity=data.get('flow_intensity'),
            notes=data.get('notes')
        )
        
        db.session.add(cycle)
        db.session.commit()
        
        # Recalculate predictions
        calculate_cycle_predictions(current_user)
        
        return jsonify({
            'success': True,
            'cycle': {
                'id': cycle.id,
                'start_date': cycle.start_date.isoformat(),
                'end_date': cycle.end_date.isoformat() if cycle.end_date else None
            }
        }), 201
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@api_bp.route('/predictions', methods=['GET'])
@login_required
def get_predictions():
    """Get cycle predictions"""
    prediction = calculate_cycle_predictions(current_user)
    
    if not prediction:
        return jsonify({'message': 'Not enough data for predictions'}), 404
    
    return jsonify({
        'average_cycle_length': prediction.average_cycle_length,
        'cycle_variability': prediction.cycle_variability,
        'cycle_stability_score': prediction.cycle_stability_score,
        'predicted_next_period': prediction.predicted_next_period.isoformat(),
        'predicted_ovulation': prediction.predicted_ovulation.isoformat(),
        'fertile_window_start': prediction.fertile_window_start.isoformat(),
        'fertile_window_end': prediction.fertile_window_end.isoformat(),
        'prediction_confidence': prediction.prediction_confidence,
        'data_points_used': prediction.data_points_used
    })


@api_bp.route('/symptoms', methods=['GET'])
@login_required
def get_symptoms():
    """Get all symptoms"""
    limit = request.args.get('limit', 30, type=int)
    symptoms = Symptom.query.filter_by(user_id=current_user.id).order_by(Symptom.date.desc()).limit(limit).all()
    
    return jsonify({
        'symptoms': [{
            'id': s.id,
            'date': s.date.isoformat(),
            'mood': s.mood,
            'cramps': s.cramps,
            'headache': s.headache,
            'energy': s.energy,
            'bloating': s.bloating,
            'breast_tenderness': s.breast_tenderness,
            'acne': s.acne,
            'notes': s.notes
        } for s in symptoms]
    })


@api_bp.route('/symptoms', methods=['POST'])
@login_required
def create_symptom():
    """Create symptom log"""
    data = request.get_json()
    
    try:
        date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        
        # Check for existing symptom on this date
        existing = Symptom.query.filter_by(user_id=current_user.id, date=date).first()
        if existing:
            return jsonify({'success': False, 'error': 'Symptom already exists for this date'}), 400
        
        symptom = Symptom(
            user_id=current_user.id,
            date=date,
            mood=data.get('mood'),
            cramps=data.get('cramps'),
            headache=data.get('headache'),
            energy=data.get('energy'),
            bloating=data.get('bloating', False),
            breast_tenderness=data.get('breast_tenderness', False),
            acne=data.get('acne', False),
            notes=data.get('notes')
        )
        
        db.session.add(symptom)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'symptom': {
                'id': symptom.id,
                'date': symptom.date.isoformat()
            }
        }), 201
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@api_bp.route('/pregnancy', methods=['GET'])
@login_required
def get_pregnancy():
    """Get active pregnancy"""
    pregnancy = Pregnancy.query.filter_by(user_id=current_user.id, is_active=True).first()
    
    if not pregnancy:
        return jsonify({'message': 'No active pregnancy'}), 404
    
    pregnancy_data = calculate_pregnancy_details(pregnancy)
    
    return jsonify(pregnancy_data)


@api_bp.route('/insights', methods=['GET'])
@login_required
def get_insights():
    """Get health insights"""
    insights = generate_health_insights(current_user)
    
    return jsonify({
        'insights': insights
    })


@api_bp.route('/export/data', methods=['GET'])
@login_required
def export_data():
    """Export all user data"""
    cycles = Cycle.query.filter_by(user_id=current_user.id).all()
    symptoms = Symptom.query.filter_by(user_id=current_user.id).all()
    
    return jsonify({
        'user': {
            'username': current_user.username,
            'email': current_user.email
        },
        'cycles': [{
            'start_date': c.start_date.isoformat(),
            'end_date': c.end_date.isoformat() if c.end_date else None,
            'flow_intensity': c.flow_intensity,
            'notes': c.notes
        } for c in cycles],
        'symptoms': [{
            'date': s.date.isoformat(),
            'mood': s.mood,
            'cramps': s.cramps,
            'headache': s.headache,
            'energy': s.energy,
            'notes': s.notes
        } for s in symptoms]
    })
