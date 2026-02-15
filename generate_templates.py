#!/usr/bin/env python3
"""
Template Generator - Creates all remaining HTML templates
"""

import os

templates_dir = '/home/claude/womens_health_app/app/templates'

# Define all templates
templates = {
    'cycle/add.html': '''{% extends "base.html" %}
{% block title %}Log Period{% endblock %}
{% block content %}
<div class="glass-card fade-in" style="max-width: 600px; margin: 0 auto;">
    <h2 class="gradient-text mb-3">📅 Log New Period</h2>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.start_date.label(class="form-label") }}
            {{ form.start_date(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.end_date.label(class="form-label") }}
            {{ form.end_date(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.flow_intensity.label(class="form-label") }}
            {{ form.flow_intensity(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.notes.label(class="form-label") }}
            {{ form.notes(class="form-control") }}
        </div>
        <button type="submit" class="glass-button w-full">Save Period Log</button>
    </form>
</div>
{% endblock %}''',

    'cycle/edit.html': '''{% extends "base.html" %}
{% block title %}Edit Cycle{% endblock %}
{% block content %}
<div class="glass-card fade-in" style="max-width: 600px; margin: 0 auto;">
    <h2 class="gradient-text mb-3">✏️ Edit Cycle</h2>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.start_date.label(class="form-label") }}
            {{ form.start_date(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.end_date.label(class="form-label") }}
            {{ form.end_date(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.flow_intensity.label(class="form-label") }}
            {{ form.flow_intensity(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.notes.label(class="form-label") }}
            {{ form.notes(class="form-control") }}
        </div>
        <button type="submit" class="glass-button w-full">Update Cycle</button>
    </form>
</div>
{% endblock %}''',

    'cycle/index.html': '''{% extends "base.html" %}
{% block title %}Cycle Tracking{% endblock %}
{% block content %}
<div class="flex-between mb-4 fade-in">
    <h2 class="gradient-text">📅 Cycle Tracking</h2>
    <a href="{{ url_for('cycle.add') }}"><button class="glass-button">+ Log Period</button></a>
</div>
{% if prediction %}
<div class="glass-card fade-in-delay-1 mb-4">
    <h3 class="mb-3">📊 Cycle Statistics</h3>
    <div class="dashboard-grid">
        <div class="stat-card">
            <div class="stat-value">{{ prediction.average_cycle_length }}</div>
            <div class="stat-label">Avg Cycle Length</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{{ prediction.cycle_stability_score }}%</div>
            <div class="stat-label">Stability Score</div>
        </div>
    </div>
</div>
{% endif %}
<div class="table-container fade-in-delay-2">
    <table>
        <thead><tr><th>Start Date</th><th>End Date</th><th>Length</th><th>Actions</th></tr></thead>
        <tbody>
            {% for cycle in cycles %}
            <tr>
                <td>{{ cycle.start_date.strftime('%b %d, %Y') }}</td>
                <td>{{ cycle.end_date.strftime('%b %d, %Y') if cycle.end_date else 'Ongoing' }}</td>
                <td>{{ cycle.cycle_length or '--' }} days</td>
                <td>
                    <a href="{{ url_for('cycle.edit', id=cycle.id') }}" style="color: var(--primary-pink);">Edit</a>
                    <a href="javascript:void(0)" onclick="confirmDelete('{{ url_for('cycle.delete', id=cycle.id) }}', 'cycle')" style="color: #EF4444; margin-left: 1rem;">Delete</a>
                </td>
            </tr>
            {% else %}
            <tr><td colspan="4" class="text-center" style="padding: 2rem;">No cycles logged yet!</td></tr>
            {% endfor %}
        </tbody>
    </table>
</div>
{% endblock %}''',

    'cycle/analytics.html': '''{% extends "base.html" %}
{% block title %}Cycle Analytics{% endblock %}
{% block content %}
<h2 class="gradient-text mb-4 fade-in">📈 Cycle Analytics</h2>
<div class="glass-card fade-in-delay-1" style="min-height: 400px;">
    <canvas id="cycleChart" style="max-height: 350px;"></canvas>
</div>
{% endblock %}
{% block extra_js %}
<script>
const data = {{ cycle_data | tojson }};
const labels = data.map(d => d.date);
const lengths = data.map(d => d.length);
createLineChart('cycleChart', labels, [{
    label: 'Cycle Length (days)',
    data: lengths,
    borderColor: '#F472B6',
    backgroundColor: 'rgba(244, 114, 182, 0.1)',
    tension: 0.4
}]);
</script>
{% endblock %}''',

    'symptom/index.html': '''{% extends "base.html" %}
{% block title %}Symptoms{% endblock %}
{% block content %}
<div class="flex-between mb-4 fade-in">
    <h2 class="gradient-text">💭 Symptom Tracking</h2>
    <a href="{{ url_for('symptom.add') }}"><button class="glass-button">+ Log Symptoms</button></a>
</div>
<div class="table-container fade-in-delay-1">
    <table>
        <thead><tr><th>Date</th><th>Mood</th><th>Cramps</th><th>Energy</th><th>Actions</th></tr></thead>
        <tbody>
            {% for s in symptoms %}
            <tr>
                <td>{{ s.date.strftime('%b %d, %Y') }}</td>
                <td>{{ s.mood if s.mood else '--' }}/10</td>
                <td>{{ s.cramps if s.cramps else '--' }}/10</td>
                <td>{{ s.energy if s.energy else '--' }}/10</td>
                <td>
                    <a href="{{ url_for('symptom.edit', id=s.id) }}" style="color: var(--primary-pink);">Edit</a>
                    <a href="javascript:void(0)" onclick="confirmDelete('{{ url_for('symptom.delete', id=s.id) }}', 'symptom')" style="color: #EF4444; margin-left: 1rem;">Delete</a>
                </td>
            </tr>
            {% else %}
            <tr><td colspan="5" class="text-center" style="padding: 2rem;">No symptoms logged yet!</td></tr>
            {% endfor %}
        </tbody>
    </table>
</div>
{% endblock %}''',

    'symptom/add.html': '''{% extends "base.html" %}
{% block title %}Log Symptoms{% endblock %}
{% block content %}
<div class="glass-card fade-in" style="max-width: 600px; margin: 0 auto;">
    <h2 class="gradient-text mb-3">💭 Log Daily Symptoms</h2>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.date.label(class="form-label") }}
            {{ form.date(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.mood.label(class="form-label") }}
            {{ form.mood(class="form-control", placeholder="0 (terrible) to 10 (excellent)") }}
        </div>
        <div class="form-group">
            {{ form.cramps.label(class="form-label") }}
            {{ form.cramps(class="form-control", placeholder="0 (none) to 10 (severe)") }}
        </div>
        <div class="form-group">
            {{ form.headache.label(class="form-label") }}
            {{ form.headache(class="form-control", placeholder="0 (none) to 10 (severe)") }}
        </div>
        <div class="form-group">
            {{ form.energy.label(class="form-label") }}
            {{ form.energy(class="form-control", placeholder="0 (exhausted) to 10 (energetic)") }}
        </div>
        <div class="checkbox-group mb-2">
            {{ form.bloating() }} {{ form.bloating.label() }}
        </div>
        <div class="checkbox-group mb-2">
            {{ form.breast_tenderness() }} {{ form.breast_tenderness.label() }}
        </div>
        <div class="checkbox-group mb-3">
            {{ form.acne() }} {{ form.acne.label() }}
        </div>
        <div class="form-group">
            {{ form.notes.label(class="form-label") }}
            {{ form.notes(class="form-control") }}
        </div>
        <button type="submit" class="glass-button w-full">Save Symptoms</button>
    </form>
</div>
{% endblock %}''',

    'symptom/edit.html': '''{% extends "base.html" %}
{% block title %}Edit Symptoms{% endblock %}
{% block content %}
<div class="glass-card fade-in" style="max-width: 600px; margin: 0 auto;">
    <h2 class="gradient-text mb-3">✏️ Edit Symptoms</h2>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.date.label(class="form-label") }}
            {{ form.date(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.mood.label(class="form-label") }}
            {{ form.mood(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.cramps.label(class="form-label") }}
            {{ form.cramps(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.headache.label(class="form-label") }}
            {{ form.headache(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.energy.label(class="form-label") }}
            {{ form.energy(class="form-control") }}
        </div>
        <div class="checkbox-group mb-2">
            {{ form.bloating() }} {{ form.bloating.label() }}
        </div>
        <div class="checkbox-group mb-2">
            {{ form.breast_tenderness() }} {{ form.breast_tenderness.label() }}
        </div>
        <div class="checkbox-group mb-3">
            {{ form.acne() }} {{ form.acne.label() }}
        </div>
        <div class="form-group">
            {{ form.notes.label(class="form-label") }}
            {{ form.notes(class="form-control") }}
        </div>
        <button type="submit" class="glass-button w-full">Update Symptoms</button>
    </form>
</div>
{% endblock %}''',

    'symptom/charts.html': '''{% extends "base.html" %}
{% block title %}Symptom Charts{% endblock %}
{% block content %}
<h2 class="gradient-text mb-4 fade-in">📊 Symptom Analytics</h2>
<div class="glass-card fade-in-delay-1" style="min-height: 400px;">
    <canvas id="symptomChart" style="max-height: 350px;"></canvas>
</div>
{% endblock %}
{% block extra_js %}
<script>
const data = {{ symptom_data | tojson }};
createLineChart('symptomChart', data.dates, [
    {label: 'Mood', data: data.mood, borderColor: '#F472B6', tension: 0.4},
    {label: 'Energy', data: data.energy, borderColor: '#4ADE80', tension: 0.4},
    {label: 'Cramps', data: data.cramps, borderColor: '#EF4444', tension: 0.4}
]);
</script>
{% endblock %}''',

    'pregnancy/index.html': '''{% extends "base.html" %}
{% block title %}Pregnancy Tracker{% endblock %}
{% block content %}
<h2 class="gradient-text mb-4 fade-in">🤰 Pregnancy Journey</h2>
{% if pregnancy_data %}
<div class="glass-card fade-in-delay-1 mb-4">
    <div class="text-center mb-3">
        <h1 style="font-size: 3rem; color: var(--primary-pink);">Week {{ pregnancy_data.current_week }}</h1>
        <p style="font-size: 1.2rem; color: var(--text-light);">Trimester {{ pregnancy_data.trimester }}</p>
    </div>
    <div class="dashboard-grid">
        <div class="stat-card">
            <div class="stat-value">{{ pregnancy_data.days_remaining }}</div>
            <div class="stat-label">Days to go</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{{ pregnancy_data.baby_size }}</div>
            <div class="stat-label">Baby size</div>
        </div>
    </div>
</div>
<div class="flex gap-2 mb-4">
    <a href="{{ url_for('pregnancy.add_log') }}" class="w-full"><button class="glass-button w-full">Add Weekly Log</button></a>
    <a href="{{ url_for('pregnancy.appointments') }}" class="w-full"><button class="glass-button w-full">Appointments</button></a>
</div>
{% endif %}
{% endblock %}''',

    'pregnancy/setup.html': '''{% extends "base.html" %}
{% block title %}Setup Pregnancy{% endblock %}
{% block content %}
<div class="glass-card fade-in" style="max-width: 600px; margin: 0 auto;">
    <h2 class="gradient-text mb-3 text-center">🤰 Start Pregnancy Tracking</h2>
    <p class="text-center mb-4" style="color: var(--text-light);">Congratulations! Let's set up your pregnancy tracker.</p>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.lmp_date.label(class="form-label") }}
            {{ form.lmp_date(class="form-control") }}
            <small style="color: var(--text-light);">First day of your last menstrual period</small>
        </div>
        <div class="form-group">
            {{ form.notes.label(class="form-label") }}
            {{ form.notes(class="form-control") }}
        </div>
        <button type="submit" class="glass-button w-full">Initialize Pregnancy Tracker 🎉</button>
    </form>
</div>
{% endblock %}''',

    'pregnancy/add_log.html': '''{% extends "base.html" %}
{% block title %}Weekly Log{% endblock %}
{% block content %}
<div class="glass-card fade-in" style="max-width: 600px; margin: 0 auto;">
    <h2 class="gradient-text mb-3">📝 Weekly Pregnancy Log</h2>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.week_number.label(class="form-label") }}
            {{ form.week_number(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.log_date.label(class="form-label") }}
            {{ form.log_date(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.weight.label(class="form-label") }}
            {{ form.weight(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.blood_pressure_systolic.label(class="form-label") }}
            {{ form.blood_pressure_systolic(class="form-control", placeholder="e.g., 120") }}
        </div>
        <div class="form-group">
            {{ form.blood_pressure_diastolic.label(class="form-label") }}
            {{ form.blood_pressure_diastolic(class="form-control", placeholder="e.g., 80") }}
        </div>
        <div class="checkbox-group mb-2">
            {{ form.nausea() }} {{ form.nausea.label() }}
        </div>
        <div class="checkbox-group mb-2">
            {{ form.fatigue() }} {{ form.fatigue.label() }}
        </div>
        <div class="checkbox-group mb-2">
            {{ form.back_pain() }} {{ form.back_pain.label() }}
        </div>
        <div class="checkbox-group mb-3">
            {{ form.swelling() }} {{ form.swelling.label() }}
        </div>
        <div class="form-group">
            {{ form.notes.label(class="form-label") }}
            {{ form.notes(class="form-control") }}
        </div>
        <button type="submit" class="glass-button w-full">Save Weekly Log</button>
    </form>
</div>
{% endblock %}''',

    'pregnancy/edit_log.html': '''{% extends "base.html" %}
{% block title %}Edit Log{% endblock %}
{% block content %}
<div class="glass-card fade-in" style="max-width: 600px; margin: 0 auto;">
    <h2 class="gradient-text mb-3">✏️ Edit Weekly Log</h2>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.week_number.label(class="form-label") }}
            {{ form.week_number(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.log_date.label(class="form-label") }}
            {{ form.log_date(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.weight.label(class="form-label") }}
            {{ form.weight(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.blood_pressure_systolic.label(class="form-label") }}
            {{ form.blood_pressure_systolic(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.blood_pressure_diastolic.label(class="form-label") }}
            {{ form.blood_pressure_diastolic(class="form-control") }}
        </div>
        <div class="checkbox-group mb-2">
            {{ form.nausea() }} {{ form.nausea.label() }}
        </div>
        <div class="checkbox-group mb-2">
            {{ form.fatigue() }} {{ form.fatigue.label() }}
        </div>
        <div class="checkbox-group mb-2">
            {{ form.back_pain() }} {{ form.back_pain.label() }}
        </div>
        <div class="checkbox-group mb-3">
            {{ form.swelling() }} {{ form.swelling.label() }}
        </div>
        <div class="form-group">
            {{ form.notes.label(class="form-label") }}
            {{ form.notes(class="form-control") }}
        </div>
        <button type="submit" class="glass-button w-full">Update Log</button>
    </form>
</div>
{% endblock %}''',

    'pregnancy/appointments.html': '''{% extends "base.html" %}
{% block title %}Appointments{% endblock %}
{% block content %}
<div class="flex-between mb-4 fade-in">
    <h2 class="gradient-text">👩‍⚕️ Medical Appointments</h2>
    <a href="{{ url_for('pregnancy.add_appointment') }}"><button class="glass-button">+ Schedule</button></a>
</div>
<div class="table-container fade-in-delay-1">
    <table>
        <thead><tr><th>Date & Time</th><th>Type</th><th>Doctor</th><th>Actions</th></tr></thead>
        <tbody>
            {% for apt in appointments %}
            <tr>
                <td>{{ apt.appointment_date.strftime('%b %d, %Y %I:%M %p') }}</td>
                <td>{{ apt.appointment_type }}</td>
                <td>{{ apt.doctor_name or '--' }}</td>
                <td>
                    <a href="javascript:void(0)" onclick="confirmDelete('{{ url_for('pregnancy.delete_appointment', id=apt.id) }}', 'appointment')" style="color: #EF4444;">Delete</a>
                </td>
            </tr>
            {% else %}
            <tr><td colspan="4" class="text-center" style="padding: 2rem;">No appointments scheduled</td></tr>
            {% endfor %}
        </tbody>
    </table>
</div>
{% endblock %}''',

    'pregnancy/add_appointment.html': '''{% extends "base.html" %}
{% block title %}Schedule Appointment{% endblock %}
{% block content %}
<div class="glass-card fade-in" style="max-width: 600px; margin: 0 auto;">
    <h2 class="gradient-text mb-3">👩‍⚕️ Schedule Appointment</h2>
    <form method="POST">
        {{ form.hidden_tag() }}
        <div class="form-group">
            {{ form.appointment_date.label(class="form-label") }}
            {{ form.appointment_date(class="form-control", type="datetime-local") }}
        </div>
        <div class="form-group">
            {{ form.appointment_type.label(class="form-label") }}
            {{ form.appointment_type(class="form-control", placeholder="e.g., Checkup, Ultrasound") }}
        </div>
        <div class="form-group">
            {{ form.doctor_name.label(class="form-label") }}
            {{ form.doctor_name(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.location.label(class="form-label") }}
            {{ form.location(class="form-control") }}
        </div>
        <div class="form-group">
            {{ form.notes.label(class="form-label") }}
            {{ form.notes(class="form-control") }}
        </div>
        <button type="submit" class="glass-button w-full">Schedule Appointment</button>
    </form>
</div>
{% endblock %}'''
}

# Create all templates
for path, content in templates.items():
    full_path = os.path.join(templates_dir, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w') as f:
        f.write(content)
    print(f'Created: {path}')

print('\n✅ All templates created successfully!')
