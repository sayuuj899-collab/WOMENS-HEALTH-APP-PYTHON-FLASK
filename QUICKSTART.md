# 🚀 QUICK START GUIDE

## Get Your Women's Health App Running in 3 Minutes!

### Step 1: Install Dependencies (1 minute)
```bash
cd womens_health_app
pip install -r requirements.txt
```

### Step 2: Run the Application (30 seconds)
```bash
python run.py
```

### Step 3: Open in Browser (30 seconds)
```
Visit: http://localhost:5000
```

That's it! 🎉

---

## First Time Setup

### 1. Create Your Account
- Click "Register"
- Fill in your details
- Create a secure password
- Click "Create Account"

### 2. Start Tracking
**Option A: Track Your Cycle**
- Go to "Cycles" → "Log Period"
- Enter your last period start date
- Save!

**Option B: Start Pregnancy Tracking**
- Go to "Profile"
- Click "Enable" pregnancy mode
- Go to "Pregnancy" → "Setup"
- Enter your Last Menstrual Period date
- Done!

---

## What You Get

### 📊 Dashboard
Your personalized health overview with:
- Days until next period (or pregnancy week)
- Current cycle phase
- Quick action buttons
- Health insights and alerts

### 📅 Cycle Tracking
- Log periods with dates and flow
- View all your cycles
- See beautiful analytics charts
- Get smart predictions

### 💭 Symptom Tracking
- Log daily symptoms
- Rate mood, cramps, headache, energy
- Track additional symptoms
- View symptom charts

### 🤰 Pregnancy Features (when enabled)
- Week-by-week tracking
- Baby size comparisons
- Weekly health logs
- Appointment scheduler
- Due date countdown

---

## Tips for Best Results

### For Cycle Tracking
✓ Log at least 2-3 cycles for accurate predictions
✓ Update period end dates when they finish
✓ Log symptoms daily for better insights

### For Pregnancy Tracking
✓ Enable pregnancy mode from Profile
✓ Add weekly logs to track your progress
✓ Schedule all appointments in advance
✓ Monitor blood pressure readings

---

## Troubleshooting

### App Won't Start?
```bash
# Make sure you're in the right directory
cd womens_health_app

# Install dependencies again
pip install -r requirements.txt

# Try running
python run.py
```

### Can't See Predictions?
- You need at least 2 logged cycles
- Make sure cycle dates are correct
- Predictions calculate automatically

### Forgot Password?
- Currently no password reset (this is a demo)
- You can create a new account
- Or delete the database and start fresh:
  ```bash
  rm instance/womens_health.db
  python run.py
  ```

---

## Project Structure Quick Reference

```
womens_health_app/
├── run.py              ← START HERE! Run this file
├── requirements.txt    ← Dependencies to install
├── config.py          ← App configuration
├── app/
│   ├── models.py      ← Database tables
│   ├── forms.py       ← Input forms
│   ├── utils.py       ← Prediction algorithms
│   ├── routes/        ← All the pages
│   ├── static/        ← CSS & JavaScript
│   └── templates/     ← HTML pages
└── instance/
    └── womens_health.db  ← Your data (auto-created)
```

---

## Common Commands

### Run the app
```bash
python run.py
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Reset database (fresh start)
```bash
rm instance/womens_health.db
python run.py
```

### Activate virtual environment (recommended)
```bash
# Create once:
python3 -m venv venv

# Activate:
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
```

---

## Default Settings

- **Port:** 5000
- **Host:** localhost (127.0.0.1)
- **Database:** SQLite (auto-created)
- **Theme:** Light (toggle dark mode in app)
- **Mode:** Development (debug enabled)

---

## Features at a Glance

| Feature | Description |
|---------|-------------|
| 🩸 Cycle Tracking | Log periods, get predictions |
| 💭 Symptoms | Daily logging with charts |
| 🤰 Pregnancy | Week-by-week tracker |
| 📊 Analytics | Beautiful visualizations |
| 🧠 Insights | Smart health recommendations |
| 📱 Responsive | Works on mobile |
| 🎨 Beautiful | Pink glassmorphism UI |
| 🔒 Secure | Encrypted passwords |
| 📥 Export | Download your data |
| 🌙 Dark Mode | Easy on the eyes |

---

## Need Help?

1. Check the README.md for detailed documentation
2. Look at the code comments
3. Review Flask documentation: https://flask.palletsprojects.com
4. Check SQLAlchemy docs: https://www.sqlalchemy.org

---

## 🌸 Enjoy Your Health Tracking Journey!

**Remember:** This app is designed to help you understand your body better.
Always consult healthcare professionals for medical advice.

---

Made with 💖 for women's wellness
