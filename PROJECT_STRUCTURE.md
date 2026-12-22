# 📂 Career AI - Project Structure

```
career-ai-enhanced/
│
├── 📄 app.py                           # Main Flask Application
│   ├── Authentication Routes
│   │   ├── /login (GET, POST)
│   │   ├── /register (GET, POST)
│   │   └── /logout
│   │
│   ├── Dashboard & Profile Routes
│   │   ├── /dashboard
│   │   ├── /profile (GET, POST)
│   │   └── /skills (GET, POST)
│   │
│   ├── Career Recommendation Routes
│   │   └── /career_recommendation (GET, POST)
│   │
│   └── API Routes
│       └── /api/stats
│
├── 📊 dataset.csv                      # ML Training Data
│   └── Columns: Skills, Interest, Career
│
├── 🗄️ career_ai.db                     # SQLite Database (auto-generated)
│   ├── users table
│   ├── profiles table
│   ├── user_skills table
│   └── career_recommendations table
│
├── 📦 requirements.txt                 # Python Dependencies
│   ├── Flask==3.0.0
│   ├── pandas==2.1.4
│   ├── scikit-learn==1.3.2
│   └── Werkzeug==3.0.1
│
├── 📖 README.md                        # Comprehensive Documentation
├── 🚀 QUICKSTART.md                    # Quick Start Guide
│
├── static/                             # Static Assets
│   ├── css/
│   │   └── style.css                  # Modern CSS Styling
│   │       ├── CSS Variables
│   │       ├── Auth Pages Styling
│   │       ├── Dashboard Layout
│   │       ├── Card Components
│   │       ├── Forms & Buttons
│   │       ├── Animations
│   │       └── Responsive Design
│   │
│   └── js/                            # JavaScript (future)
│       └── (Add custom JS here)
│
└── templates/                          # HTML Templates
    │
    ├── 🔐 Authentication
    │   ├── login.html                 # Login Page
    │   │   ├── Email & Password Form
    │   │   ├── Flash Messages
    │   │   └── Register Link
    │   │
    │   └── register.html              # Registration Page
    │       ├── Name, Email, Password Form
    │       ├── Validation
    │       └── Login Link
    │
    ├── 📊 Dashboard
    │   └── dashboard.html             # Main Dashboard
    │       ├── Navigation Bar
    │       ├── User Avatar
    │       ├── Welcome Header
    │       ├── Stats Cards (Profile, Skills, Recommendations)
    │       ├── Recent Skills Grid
    │       └── Recent Recommendations List
    │
    ├── 👤 Profile Management
    │   └── profile.html               # Profile Editor
    │       ├── Personal Info Form
    │       │   ├── Phone
    │       │   ├── Date of Birth
    │       │   ├── Education
    │       │   ├── Experience Years
    │       │   ├── Current Position
    │       │   └── Bio
    │       └── Account Info Display
    │
    ├── 🎓 Skills Management
    │   └── skills.html                # Skills Page
    │       ├── Add Skill Form
    │       │   ├── Skill Name
    │       │   └── Proficiency Level
    │       ├── Skills Grid Display
    │       ├── Delete Skill Buttons
    │       └── Popular Skills Reference
    │
    └── 💼 Career Recommendations
        ├── career_recommendation.html  # Recommendation Form
        │   ├── Primary Skill Selector
        │   ├── Interest Selector
        │   └── "How It Works" Info
        │
        └── recommendation_result.html  # Results Display
            ├── Celebration Animation
            ├── Recommended Career
            ├── Profile Match Details
            ├── Career Description
            ├── Next Steps Guide
            └── Action Buttons
```

## 🎯 Key Components

### Backend (app.py)
- **Flask Application**: Main web server
- **SQLite Database**: User data storage
- **ML Model**: Decision Tree Classifier for predictions
- **Authentication**: Secure login/register system
- **Session Management**: User session tracking
- **API Endpoints**: Stats and data access

### Frontend (HTML/CSS)
- **Modern Design**: Gradient backgrounds, card layouts
- **Responsive**: Works on all screen sizes
- **Interactive**: Hover effects, animations
- **User-Friendly**: Clear navigation, intuitive forms
- **Flash Messages**: Real-time user feedback

### Database Schema
- **users**: Authentication and basic info
- **profiles**: Extended user details
- **user_skills**: Skill inventory with proficiency
- **career_recommendations**: History of all recommendations

### Machine Learning
- **Algorithm**: Decision Tree Classifier
- **Features**: Skills + Interest
- **Output**: Career Path Recommendation
- **Training Data**: dataset.csv

## 🔄 Data Flow

```
User Registration
    ↓
Create Account in users table
    ↓
Initialize empty profile
    ↓
User Login
    ↓
Session Created
    ↓
Access Dashboard
    ↓
Complete Profile → Save to profiles table
    ↓
Add Skills → Save to user_skills table
    ↓
Get Recommendation
    ↓
ML Model Prediction
    ↓
Save to career_recommendations table
    ↓
Display Results
```

## 🎨 Color Scheme

- **Primary**: #4f46e5 (Indigo)
- **Secondary**: #06b6d4 (Cyan)
- **Success**: #10b981 (Green)
- **Danger**: #ef4444 (Red)
- **Warning**: #f59e0b (Amber)

## 📱 Responsive Breakpoints

- **Desktop**: 1200px+
- **Tablet**: 768px - 1199px
- **Mobile**: < 768px

---

**Total Files**: 14
**Lines of Code**: ~2000+
**Database Tables**: 4
**Routes**: 10+
**Features**: 15+
