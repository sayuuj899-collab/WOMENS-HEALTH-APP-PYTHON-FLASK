from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, DateField, TextAreaField, SelectField, IntegerField, BooleanField, DateTimeField, FloatField
from wtforms.validators import DataRequired, EqualTo, Length, ValidationError, Optional, NumberRange
from app.models import User

class RegistrationForm(FlaskForm):
    """User registration form"""
    username = StringField('Username', validators=[
        DataRequired(),
        Length(min=3, max=80)
    ])
    email = StringField('Email', validators=[
        DataRequired()
    ])
    full_name = StringField('Full Name', validators=[
        Length(max=120)
    ])
    date_of_birth = DateField('Date of Birth', validators=[Optional()])
    password = PasswordField('Password', validators=[
        DataRequired(),
        Length(min=6, message='Password must be at least 6 characters')
    ])
    confirm_password = PasswordField('Confirm Password', validators=[
        DataRequired(),
        EqualTo('password', message='Passwords must match')
    ])
    
    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError('Username already taken.')
    
    def validate_email(self, field):
        if User.query.filter_by(email=field.data).first():
            raise ValidationError('Email already registered.')

class LoginForm(FlaskForm):
    """User login form"""
    email = StringField('Email', validators=[
        DataRequired()
    ])
    password = PasswordField('Password', validators=[
        DataRequired()
    ])

class CycleForm(FlaskForm):
    """Menstrual cycle logging form"""
    start_date = DateField('Period Start Date', validators=[DataRequired()])
    end_date = DateField('Period End Date', validators=[Optional()])
    flow_intensity = SelectField('Flow Intensity', 
                                choices=[('', 'Select...'), ('light', 'Light'), ('moderate', 'Moderate'), ('heavy', 'Heavy')],
                                validators=[Optional()])
    notes = TextAreaField('Notes', validators=[Optional(), Length(max=500)])

class SymptomForm(FlaskForm):
    """Daily symptom tracking form"""
    date = DateField('Date', validators=[DataRequired()])
    mood = IntegerField('Mood (0-10)', validators=[Optional(), NumberRange(min=0, max=10)])
    cramps = IntegerField('Cramps (0-10)', validators=[Optional(), NumberRange(min=0, max=10)])
    headache = IntegerField('Headache (0-10)', validators=[Optional(), NumberRange(min=0, max=10)])
    energy = IntegerField('Energy Level (0-10)', validators=[Optional(), NumberRange(min=0, max=10)])
    bloating = BooleanField('Bloating')
    breast_tenderness = BooleanField('Breast Tenderness')
    acne = BooleanField('Acne')
    notes = TextAreaField('Notes', validators=[Optional(), Length(max=500)])

class PregnancyForm(FlaskForm):
    """Pregnancy initialization form"""
    lmp_date = DateField('Last Menstrual Period (LMP)', validators=[DataRequired()])
    notes = TextAreaField('Notes', validators=[Optional(), Length(max=500)])

class WeeklyLogForm(FlaskForm):
    """Weekly pregnancy log form"""
    week_number = IntegerField('Week Number', validators=[DataRequired(), NumberRange(min=1, max=42)])
    log_date = DateField('Log Date', validators=[DataRequired()])
    weight = FloatField('Weight (kg)', validators=[Optional(), NumberRange(min=30, max=200)])
    blood_pressure_systolic = IntegerField('Blood Pressure (Systolic)', validators=[Optional(), NumberRange(min=70, max=200)])
    blood_pressure_diastolic = IntegerField('Blood Pressure (Diastolic)', validators=[Optional(), NumberRange(min=40, max=130)])
    nausea = BooleanField('Nausea')
    fatigue = BooleanField('Fatigue')
    back_pain = BooleanField('Back Pain')
    swelling = BooleanField('Swelling')
    notes = TextAreaField('Notes', validators=[Optional(), Length(max=500)])

class AppointmentForm(FlaskForm):
    """Appointment scheduling form"""
    appointment_date = DateTimeField('Appointment Date & Time', 
                                    format='%Y-%m-%dT%H:%M',
                                    validators=[DataRequired()])
    appointment_type = StringField('Type', validators=[DataRequired(), Length(max=100)])
    doctor_name = StringField('Doctor Name', validators=[Optional(), Length(max=120)])
    location = StringField('Location', validators=[Optional(), Length(max=200)])
    notes = TextAreaField('Notes', validators=[Optional(), Length(max=500)])
