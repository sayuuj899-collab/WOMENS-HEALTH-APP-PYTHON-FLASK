from datetime import datetime, timedelta
from app.models import Cycle, Prediction, Pregnancy, Symptom
import statistics
from app.models import db

def calculate_cycle_predictions(user):
    """
    Calculate menstrual cycle predictions based on historical data
    Returns prediction object with statistics and predictions
    """
    # Get user's cycles, ordered by start date
    cycles = Cycle.query.filter_by(user_id=user.id).order_by(Cycle.start_date.desc()).all()
    
    if len(cycles) < 2:
        return None  # Need at least 2 cycles for prediction
    
    # Calculate cycle lengths
    cycle_lengths = []
    for i in range(len(cycles) - 1):
        current = cycles[i].start_date
        previous = cycles[i + 1].start_date
        length = (current - previous).days
        cycle_lengths.append(length)
        
        # Update cycle_length in database if not set
        if cycles[i + 1].cycle_length is None:
            cycles[i + 1].cycle_length = length
            db.session.commit()
    
    if not cycle_lengths:
        return None
    
    # Calculate statistics
    avg_cycle = statistics.mean(cycle_lengths)
    
    if len(cycle_lengths) > 1:
        variability = statistics.stdev(cycle_lengths)
        # Stability score: 100 for no variation, decreases with variability
        stability = max(0, 100 - (variability * 10))
        confidence = max(30, 100 - (variability * 5))  # Lower confidence with high variability
    else:
        variability = 0
        stability = 80
        confidence = 70
    
    # Predict next period (from most recent cycle start)
    last_cycle = cycles[0]
    predicted_next = last_cycle.start_date + timedelta(days=int(avg_cycle))
    
    # Calculate ovulation (typically 14 days before next period)
    predicted_ovulation = predicted_next - timedelta(days=14)
    
    # Fertile window (5 days before ovulation + ovulation day)
    fertile_start = predicted_ovulation - timedelta(days=5)
    fertile_end = predicted_ovulation
    
    # Create or update prediction
    prediction = Prediction.query.filter_by(user_id=user.id).first()
    if not prediction:
        prediction = Prediction(user_id=user.id)
        db.session.add(prediction)
    
    prediction.average_cycle_length = round(avg_cycle, 1)
    prediction.cycle_variability = round(variability, 1)
    prediction.cycle_stability_score = round(stability, 1)
    prediction.predicted_next_period = predicted_next
    prediction.predicted_ovulation = predicted_ovulation
    prediction.fertile_window_start = fertile_start
    prediction.fertile_window_end = fertile_end
    prediction.prediction_confidence = round(confidence, 1)
    prediction.data_points_used = len(cycle_lengths)
    prediction.calculated_at = datetime.utcnow()
    
    db.session.commit()
    
    return prediction


def get_current_cycle_phase(user, prediction):
    """
    Determine current phase of cycle
    Returns: phase name and days information
    """
    if not prediction or not prediction.predicted_next_period:
        return None
    
    today = datetime.now().date()
    
    # Check if currently on period
    recent_cycles = Cycle.query.filter_by(user_id=user.id).order_by(Cycle.start_date.desc()).limit(1).all()
    if recent_cycles:
        last_cycle = recent_cycles[0]
        if last_cycle.end_date:
            period_end = last_cycle.end_date
        else:
            # Assume average period length of 5 days
            period_end = last_cycle.start_date + timedelta(days=5)
        
        if last_cycle.start_date <= today <= period_end:
            return {
                'phase': 'menstrual',
                'phase_display': 'Menstrual Phase',
                'emoji': '🌙',
                'color': '#F87171'
            }
    
    # Check fertile window
    if prediction.fertile_window_start <= today <= prediction.fertile_window_end:
        return {
            'phase': 'fertile',
            'phase_display': 'Fertile Window',
            'emoji': '🌸',
            'color': '#FB923C'
        }
    
    # Check if ovulation day
    if today == prediction.predicted_ovulation:
        return {
            'phase': 'ovulation',
            'phase_display': 'Ovulation Day',
            'emoji': '✨',
            'color': '#FBBF24'
        }
    
    # Follicular phase (after period, before ovulation)
    if today < prediction.predicted_ovulation:
        return {
            'phase': 'follicular',
            'phase_display': 'Follicular Phase',
            'emoji': '🌱',
            'color': '#4ADE80'
        }
    
    # Luteal phase (after ovulation, before period)
    return {
        'phase': 'luteal',
        'phase_display': 'Luteal Phase',
        'emoji': '🌺',
        'color': '#A78BFA'
    }


def calculate_pregnancy_details(pregnancy):
    """
    Calculate current pregnancy week, trimester, and other details
    Updates pregnancy object
    """
    if not pregnancy or not pregnancy.is_active:
        return None
    
    today = datetime.now().date()
    lmp = pregnancy.lmp_date
    
    # Calculate days since LMP
    days_pregnant = (today - lmp).days
    
    # Calculate current week (0-42)
    current_week = days_pregnant // 7
    current_week = max(0, min(42, current_week))
    
    # Calculate trimester
    if current_week <= 13:
        trimester = 1
    elif current_week <= 27:
        trimester = 2
    else:
        trimester = 3
    
    # Update pregnancy record
    pregnancy.current_week = current_week
    pregnancy.current_trimester = trimester
    db.session.commit()
    
    # Calculate additional details
    days_remaining = max(0, 280 - days_pregnant)
    weeks_remaining = days_remaining // 7
    
    # Progress percentage
    progress = min(100, (days_pregnant / 280) * 100)
    
    # Baby size comparison by week
    baby_sizes = {
        4: "Poppy seed (2mm)",
        5: "Sesame seed (3mm)",
        6: "Lentil (5mm)",
        7: "Blueberry (1cm)",
        8: "Raspberry (1.5cm)",
        9: "Cherry (2.3cm)",
        10: "Strawberry (3.1cm)",
        11: "Fig (4.1cm)",
        12: "Lime (5.4cm)",
        13: "Peapod (7.4cm)",
        14: "Lemon (8.7cm)",
        15: "Apple (10.1cm)",
        16: "Avocado (11.6cm)",
        17: "Pear (13cm)",
        18: "Sweet Potato (14.2cm)",
        19: "Mango (15.3cm)",
        20: "Banana (16.4cm)",
        24: "Cantaloupe (30cm)",
        28: "Large Eggplant (37cm)",
        32: "Butternut Squash (42cm)",
        36: "Honeydew Melon (47cm)",
        40: "Small Watermelon (51cm)"
    }
    
    baby_size = baby_sizes.get(current_week, "Growing beautifully")
    
    return {
        'current_week': current_week,
        'trimester': trimester,
        'days_pregnant': days_pregnant,
        'days_remaining': days_remaining,
        'weeks_remaining': weeks_remaining,
        'progress': round(progress, 1),
        'baby_size': baby_size,
        'due_date': pregnancy.due_date
    }


def generate_health_insights(user):
    """
    Generate personalized health insights and recommendations
    Returns list of insight dictionaries
    """
    insights = []
    
    # Analyze cycles
    cycles = Cycle.query.filter_by(user_id=user.id).order_by(Cycle.start_date.desc()).limit(6).all()
    if len(cycles) >= 3:
        cycle_lengths = []
        for i in range(len(cycles) - 1):
            length = (cycles[i].start_date - cycles[i + 1].start_date).days
            cycle_lengths.append(length)
        
        avg_cycle = statistics.mean(cycle_lengths)
        
        # Check for irregular cycles
        if len(cycle_lengths) > 1:
            variability = statistics.stdev(cycle_lengths)
            if variability > 7:
                insights.append({
                    'type': 'warning',
                    'icon': '⚠️',
                    'title': 'Irregular Cycles Detected',
                    'message': f'Your cycle variability is {variability:.1f} days. Consider consulting a healthcare provider if this persists.',
                    'color': 'amber'
                })
        
        # Check for very short or long cycles
        if avg_cycle < 21:
            insights.append({
                'type': 'info',
                'icon': 'ℹ️',
                'title': 'Short Cycle Length',
                'message': f'Your average cycle is {avg_cycle:.0f} days. Cycles shorter than 21 days may warrant medical consultation.',
                'color': 'blue'
            })
        elif avg_cycle > 35:
            insights.append({
                'type': 'info',
                'icon': 'ℹ️',
                'title': 'Long Cycle Length',
                'message': f'Your average cycle is {avg_cycle:.0f} days. Cycles longer than 35 days may indicate hormonal factors.',
                'color': 'blue'
            })
    
    # Analyze recent symptoms
    recent_symptoms = Symptom.query.filter_by(user_id=user.id).order_by(Symptom.date.desc()).limit(14).all()
    if recent_symptoms:
        high_cramps_days = sum(1 for s in recent_symptoms if s.cramps and s.cramps >= 7)
        if high_cramps_days >= 3:
            insights.append({
                'type': 'warning',
                'icon': '💊',
                'title': 'Severe Cramping Pattern',
                'message': f'You\'ve logged severe cramps on {high_cramps_days} days recently. Consider tracking pain management strategies.',
                'color': 'rose'
            })
        
        low_mood_days = sum(1 for s in recent_symptoms if s.mood and s.mood <= 3)
        if low_mood_days >= 4:
            insights.append({
                'type': 'info',
                'icon': '🧘‍♀️',
                'title': 'Mood Support',
                'message': 'Your mood has been low recently. Self-care activities and talking to someone can help.',
                'color': 'purple'
            })
    
    # Pregnancy-related insights
    if user.pregnancy_mode:
        pregnancy = Pregnancy.query.filter_by(user_id=user.id, is_active=True).first()
        if pregnancy:
            # Check blood pressure from recent logs
            from app.models import WeeklyLog
            recent_logs = WeeklyLog.query.filter_by(
                user_id=user.id,
                pregnancy_id=pregnancy.id
            ).order_by(WeeklyLog.log_date.desc()).limit(5).all()
            
            high_bp_logs = [log for log in recent_logs 
                          if log.blood_pressure_systolic and log.blood_pressure_systolic > 140]
            if high_bp_logs:
                insights.append({
                    'type': 'alert',
                    'icon': '🚨',
                    'title': 'High Blood Pressure Alert',
                    'message': 'Elevated blood pressure detected. Please contact your healthcare provider immediately.',
                    'color': 'red'
                })
    
    # Positive insights
    if not insights:
        insights.append({
            'type': 'success',
            'icon': '✨',
            'title': 'Looking Great!',
            'message': 'Your tracking data looks healthy. Keep up the great work monitoring your health!',
            'color': 'green'
        })
    
    return insights
