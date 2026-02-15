# 🌸 Women's Health Web Application

## Advanced Menstrual Cycle & Pregnancy Tracking Platform

A beautiful, production-ready women's health tracking application with pink glassmorphism design, built with Flask, SQLite, and modern web technologies.

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![License](https://img.shields.io/badge/License-MIT-pink)

---

## ✨ Features

### 🩸 **Menstrual Cycle Tracking**
- Log period start and end dates
- Track flow intensity and symptoms
- **Smart Predictions:**
  - Next period prediction
  - Ovulation window calculation
  - Fertile window detection
  - Cycle length averaging
  - Cycle stability scoring
  - Prediction confidence levels

### 💭 **Symptom Monitoring**
- Daily symptom logging (mood, cramps, headache, energy)
- Track additional symptoms (bloating, breast tenderness, acne)
- Beautiful Chart.js visualizations
- Pattern recognition across cycle phases

### 🤰 **Pregnancy Tracking** 
- Week-by-week pregnancy journey
- Automatic due date calculation (LMP + 280 days)
- Trimester detection
- Baby size comparisons
- Weekly health logs (weight, blood pressure, symptoms)
- Appointment scheduling
- Risk alerts (high BP warnings)
- Progress visualization

### 🧠 **Smart Health Insights**
- Irregular cycle detection
- PMS pattern analysis
- Personalized recommendations
- Monthly health summaries
- Risk alerts and notifications

### 🔒 **Security & Privacy**
- Secure authentication with Flask-Login
- Password hashing with Werkzeug
- CSRF protection with Flask-WTF
- Session management
- Input validation

### 📊 **Analytics & Visualizations**
- Interactive Chart.js graphs
- Cycle length trends
- Symptom correlations
- Data export (JSON format)

### 🎨 **Beautiful UI/UX**
- Pink-themed glassmorphism design
- Smooth animations and transitions
- Dark mode support
- Responsive mobile-first design
- PWA-ready structure

---

## 🏗️ Architecture

### **Backend**
- **Framework:** Flask 3.0
- **Database:** SQLite with SQLAlchemy ORM
- **Authentication:** Flask-Login
- **Forms:** Flask-WTF with CSRF protection
- **Pattern:** Modular blueprint architecture

### **Frontend**
- **HTML5** semantic markup
- **CSS3** with custom glassmorphism
- **Tailwind-inspired** utility classes
- **Chart.js** for data visualization
- **Vanilla JavaScript** for interactions

### **Project Structure**
```
womens_health_app/
├── app/
│   ├── __init__.py           # Application factory
│   ├── models.py             # SQLAlchemy models
│   ├── forms.py              # WTForms
│   ├── utils.py              # Prediction algorithms
│   ├── routes/               # Blueprint routes
│   │   ├── auth.py          # Authentication
│   │   ├── main.py          # Dashboard & profile
│   │   ├── cycle.py         # Cycle tracking
│   │   ├── symptom.py       # Symptom logging
│   │   ├── pregnancy.py     # Pregnancy features
│   │   └── api.py           # REST API endpoints
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css    # Glassmorphism styles
│   │   └── js/
│   │       └── main.js      # Interactive features
│   └── templates/           # Jinja2 templates
│       ├── base.html
│       ├── dashboard.html
│       ├── auth/
│       ├── cycle/
│       ├── symptom/
│       └── pregnancy/
├── instance/
│   └── womens_health.db     # SQLite database
├── config.py                 # Configuration
├── requirements.txt          # Dependencies
└── run.py                    # Application entry point
```

---

## 🚀 Installation & Setup

### **Prerequisites**
- Python 3.8 or higher
- pip (Python package manager)

### **Step 1: Clone or Download**
```bash
cd womens_health_app
```

### **Step 2: Create Virtual Environment (Recommended)**
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### **Step 3: Install Dependencies**
```bash
pip install -r requirements.txt
```

### **Step 4: Run the Application**
```bash
python run.py
```

The app will start on `http://localhost:5000`

### **Step 5: Create Your Account**
1. Visit `http://localhost:5000`
2. Click "Register"
3. Create your account
4. Start tracking!

---

## 📱 Usage Guide

### **Getting Started**
1. **Register** with your email and create a password
2. **Log your first period** from the Cycles page
3. **Add daily symptoms** to track patterns
4. **View dashboard** for insights and predictions

### **Cycle Tracking**
- Go to "Cycles" → "Log Period"
- Enter start date (required)
- Optionally add end date and flow intensity
- System automatically calculates predictions after 2+ cycles

### **Symptom Logging**
- Go to "Symptoms" → "Log Symptoms"
- Rate mood, cramps, headache, energy (0-10 scale)
- Check additional symptoms
- View charts to see patterns

### **Pregnancy Mode**
- Enable from Profile settings
- Go to "Pregnancy" → "Setup Pregnancy Tracking"
- Enter your Last Menstrual Period (LMP)
- System calculates due date and current week
- Add weekly logs and appointments

### **Health Insights**
- Dashboard automatically shows:
  - Irregular cycle warnings
  - Severe symptom patterns
  - Pregnancy alerts (high BP)
  - Personalized recommendations

---

## 🎨 Design Philosophy

### **Glassmorphism Aesthetic**
- Semi-transparent cards with backdrop blur
- Soft pink gradient backgrounds
- Elegant rounded corners (20px+)
- Subtle borders and shadows
- Dreamy floating shapes

### **Color Palette**
- **Primary Pink:** `#F472B6`
- **Blush:** `#FBCFE8`
- **Gradient:** `#FCE7F3` → `#E9D5FF`
- **Dark Accent:** `#BE185D`
- **Text Dark:** `#1F2937`

### **Typography**
- **Display:** Playfair Display (elegant serif)
- **Body:** Inter (clean sans-serif)

---

## 🔧 Configuration

### **Environment Variables**
```python
SECRET_KEY=your-secret-key-here
FLASK_ENV=development  # or production
DATABASE_URL=sqlite:///instance/womens_health.db
```

### **Development vs Production**
Edit `config.py` to customize:
- Session lifetime
- Cookie security
- Debug mode
- Database location

---

## 📊 Database Models

### **User**
- Authentication & profile
- Preferences (pregnancy mode, dark mode)

### **Cycle**
- Period start/end dates
- Flow intensity
- Cycle length

### **Symptom**
- Daily symptom scores
- Additional symptoms (boolean)
- Notes

### **Prediction**
- Average cycle length
- Variability & stability
- Predicted dates
- Confidence scores

### **Pregnancy**
- LMP & due date
- Current week/trimester
- Status

### **WeeklyLog**
- Weight, blood pressure
- Pregnancy symptoms
- Notes

### **Appointment**
- Date & time
- Type, doctor, location
- Reminders

---

## 🔌 API Endpoints

### **RESTful API** (for future mobile app)

```
GET  /api/health              # Health check
GET  /api/user/profile        # User profile
GET  /api/cycles              # Get all cycles
POST /api/cycles              # Create cycle
GET  /api/predictions         # Get predictions
GET  /api/symptoms            # Get symptoms
POST /api/symptoms            # Create symptom
GET  /api/pregnancy           # Get pregnancy
GET  /api/insights            # Get health insights
GET  /api/export/data         # Export all data
```

---

## 🎯 Key Algorithms

### **Cycle Length Prediction**
```python
average_cycle = mean(cycle_lengths)
predicted_next_period = last_cycle_start + average_cycle
```

### **Ovulation Calculation**
```python
ovulation_date = predicted_next_period - 14 days
fertile_window = [ovulation - 5 days, ovulation]
```

### **Cycle Stability**
```python
variability = standard_deviation(cycle_lengths)
stability_score = max(0, 100 - (variability * 10))
```

### **Pregnancy Week**
```python
days_pregnant = (today - lmp).days
current_week = days_pregnant // 7
trimester = 1 if week <= 13 else 2 if week <= 27 else 3
```

---

## 🌟 Features Showcase

### ✅ **Implemented**
- ✓ User registration & authentication
- ✓ Menstrual cycle tracking
- ✓ Period predictions
- ✓ Symptom monitoring with charts
- ✓ Pregnancy tracking
- ✓ Smart health insights
- ✓ Responsive glassmorphism UI
- ✓ Dark mode support
- ✓ Data export
- ✓ REST API
- ✓ Appointment scheduling

### 🚧 **Future Enhancements**
- Mobile app (React Native)
- Email reminders
- PDF report generation
- Multi-language support
- Backup to cloud
- Community forums
- Doctor consultation booking
- Machine learning predictions

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|-----------|
| Backend | Flask 3.0, Python 3.8+ |
| Database | SQLite, SQLAlchemy |
| Authentication | Flask-Login, Werkzeug |
| Forms | Flask-WTF, WTForms |
| Frontend | HTML5, CSS3, JavaScript |
| Charts | Chart.js 4.4 |
| Design | Custom Glassmorphism CSS |
| Fonts | Google Fonts (Playfair, Inter) |

---

## 📝 License

This project is created for educational purposes as a final-year student project.
MIT License - feel free to use and modify.

---

## 👩‍💻 Development

### **Running in Debug Mode**
```bash
export FLASK_ENV=development
python run.py
```

### **Database Reset**
```bash
rm instance/womens_health.db
python run.py  # Will recreate database
```

---

## 🎓 Academic Context

This application was built as a **final-year computer science project** demonstrating:
- Full-stack web development
- Database design & ORM
- Authentication & security
- UI/UX design principles
- Algorithm implementation
- Software architecture patterns
- RESTful API design

---

## 📧 Support

For questions or issues, please refer to the code comments or Flask/SQLAlchemy documentation.

---

## 🌸 Credits

Built with 💖 for women's wellness.

**Technologies:**
- Flask (Pallets Projects)
- SQLAlchemy (SQLAlchemy Team)
- Chart.js (Chart.js Team)
- Google Fonts

---

**🚀 Ready to track your health journey? Start the app and create your account!**

```bash
python run.py
```

Visit: `http://localhost:5000` 🌸
