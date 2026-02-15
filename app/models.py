from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    """User model for authentication and profile"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(120))
    date_of_birth = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Preferences
    pregnancy_mode = db.Column(db.Boolean, default=False)
    dark_mode = db.Column(db.Boolean, default=False)
    
    # Relationships
    cycles = db.relationship('Cycle', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    symptoms = db.relationship('Symptom', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    predictions = db.relationship('Prediction', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    pregnancy = db.relationship('Pregnancy', backref='user', uselist=False, cascade='all, delete-orphan')
    weekly_logs = db.relationship('WeeklyLog', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    appointments = db.relationship('Appointment', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class Cycle(db.Model):
    """Menstrual cycle tracking"""
    __tablename__ = 'cycles'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    start_date = db.Column(db.Date, nullable=False, index=True)
    end_date = db.Column(db.Date)
    cycle_length = db.Column(db.Integer)  # Days between this period and next
    flow_intensity = db.Column(db.String(20))  # light, moderate, heavy
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Cycle {self.start_date}>'


class Symptom(db.Model):
    """Daily symptom tracking"""
    __tablename__ = 'symptoms'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    date = db.Column(db.Date, nullable=False, index=True)
    
    # Symptom scores (0-10 scale)
    mood = db.Column(db.Integer)  # 0=terrible, 10=excellent
    cramps = db.Column(db.Integer)  # 0=none, 10=severe
    headache = db.Column(db.Integer)  # 0=none, 10=severe
    energy = db.Column(db.Integer)  # 0=exhausted, 10=energetic
    
    # Additional symptoms
    bloating = db.Column(db.Boolean, default=False)
    breast_tenderness = db.Column(db.Boolean, default=False)
    acne = db.Column(db.Boolean, default=False)
    
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('user_id', 'date', name='_user_date_uc'),)
    
    def __repr__(self):
        return f'<Symptom {self.date}>'


class Prediction(db.Model):
    """Cycle predictions and analytics"""
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Cycle statistics
    average_cycle_length = db.Column(db.Float)
    cycle_variability = db.Column(db.Float)  # Standard deviation
    cycle_stability_score = db.Column(db.Float)  # 0-100
    
    # Predictions
    predicted_next_period = db.Column(db.Date)
    predicted_ovulation = db.Column(db.Date)
    fertile_window_start = db.Column(db.Date)
    fertile_window_end = db.Column(db.Date)
    prediction_confidence = db.Column(db.Float)  # 0-100%
    
    # Metadata
    calculated_at = db.Column(db.DateTime, default=datetime.utcnow)
    data_points_used = db.Column(db.Integer)  # Number of cycles used for prediction
    
    def __repr__(self):
        return f'<Prediction for User {self.user_id}>'


class Pregnancy(db.Model):
    """Pregnancy tracking"""
    __tablename__ = 'pregnancy'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Key dates
    lmp_date = db.Column(db.Date, nullable=False)  # Last Menstrual Period
    due_date = db.Column(db.Date, nullable=False)  # Calculated: LMP + 280 days
    conception_date = db.Column(db.Date)  # Estimated
    
    # Current status
    is_active = db.Column(db.Boolean, default=True)
    current_week = db.Column(db.Integer)  # Updated dynamically
    current_trimester = db.Column(db.Integer)  # 1, 2, or 3
    
    # Additional info
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Pregnancy User {self.user_id}>'


class WeeklyLog(db.Model):
    """Weekly pregnancy logs"""
    __tablename__ = 'weekly_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    pregnancy_id = db.Column(db.Integer, db.ForeignKey('pregnancy.id'))
    
    week_number = db.Column(db.Integer, nullable=False)
    log_date = db.Column(db.Date, nullable=False)
    
    # Health metrics
    weight = db.Column(db.Float)  # kg
    blood_pressure_systolic = db.Column(db.Integer)
    blood_pressure_diastolic = db.Column(db.Integer)
    
    # Symptoms
    nausea = db.Column(db.Boolean, default=False)
    fatigue = db.Column(db.Boolean, default=False)
    back_pain = db.Column(db.Boolean, default=False)
    swelling = db.Column(db.Boolean, default=False)
    
    # Notes
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    pregnancy_rel = db.relationship('Pregnancy', backref='weekly_logs')
    
    def __repr__(self):
        return f'<WeeklyLog Week {self.week_number}>'


class Appointment(db.Model):
    """Medical appointments tracker"""
    __tablename__ = 'appointments'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    appointment_date = db.Column(db.DateTime, nullable=False, index=True)
    appointment_type = db.Column(db.String(100))  # checkup, ultrasound, blood test, etc.
    doctor_name = db.Column(db.String(120))
    location = db.Column(db.String(200))
    notes = db.Column(db.Text)
    reminder_sent = db.Column(db.Boolean, default=False)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Appointment {self.appointment_date}>'
