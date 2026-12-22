# 🎯 Career AI - Enhanced Career Recommendation System

An intelligent career guidance platform that uses machine learning to provide personalized career recommendations based on user skills and interests. Features a modern, responsive web interface with user authentication, dynamic profiles, and comprehensive skill management.

## ✨ Features

### 🔐 Authentication System
- **User Registration**: Create an account with email and password
- **Secure Login**: Password hashing using Werkzeug security
- **Session Management**: Secure user sessions throughout the application

### 📊 Dashboard
- **Personalized Overview**: Welcome screen with user statistics
- **Quick Stats**: Track your skills count and recommendations received
- **Recent Activity**: View your latest career recommendations and skills
- **Navigation**: Easy access to all features

### 👤 User Profile Management
- **Personal Information**: Store phone number, date of birth
- **Professional Details**: Education level, years of experience, current position
- **Bio Section**: Share your career story and aspirations
- **Account Information**: View registered email and full name

### 🎓 Skills Management
- **Add Skills**: Input your professional skills with proficiency levels
  - Beginner
  - Intermediate
  - Advanced
  - Expert
- **Delete Skills**: Remove outdated or incorrect skills
- **Skills Dashboard**: Visual grid display of all your skills
- **Popular Skills Reference**: See trending skills by category:
  - Technical Skills (Python, JavaScript, SQL, etc.)
  - Creative Skills (UI/UX, Design, Video Editing, etc.)
  - Business Skills (Project Management, Marketing, Sales, etc.)

### 💼 Career Recommendations
- **AI-Powered Analysis**: Machine learning model analyzes your inputs
- **Personalized Suggestions**: Get career recommendations based on:
  - Primary skill
  - Area of interest
- **Detailed Results**: 
  - Career path description
  - Why it matches your profile
  - Next steps to pursue the career
- **History Tracking**: All recommendations are saved to your profile
- **Multiple Recommendations**: Get as many recommendations as you want

### 🎨 Modern UI/UX
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Beautiful Animations**: Smooth transitions and hover effects
- **Color-Coded Elements**: Visual distinction for different sections
- **Flash Messages**: Real-time feedback for user actions
- **Gradient Backgrounds**: Eye-catching visual design
- **Card-Based Layout**: Clean, organized information display

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Extract the project files** to your desired directory

2. **Navigate to the project directory**
   ```bash
   cd career-ai
   ```

3. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Open your web browser** and visit:
   ```
   http://127.0.0.1:5000
   ```

3. **Create an account** or login if you already have one

## 📁 Project Structure

```
career-ai-enhanced/
│
├── app.py                          # Main Flask application
├── dataset.csv                     # Training data for ML model
├── requirements.txt                # Python dependencies
├── career_ai.db                    # SQLite database (auto-created)
│
├── static/
│   ├── css/
│   │   └── style.css              # Modern CSS styling
│   └── js/
│       └── (future JS files)
│
└── templates/
    ├── login.html                  # Login page
    ├── register.html               # Registration page
    ├── dashboard.html              # Main dashboard
    ├── profile.html                # User profile editor
    ├── skills.html                 # Skills management
    ├── career_recommendation.html  # Recommendation form
    └── recommendation_result.html  # Results display
```

## 🗄️ Database Schema

### Users Table
- `id`: Primary key
- `email`: User email (unique)
- `password`: Hashed password
- `full_name`: User's full name
- `created_at`: Registration timestamp

### Profiles Table
- `id`: Primary key
- `user_id`: Foreign key to users
- `phone`: Phone number
- `date_of_birth`: Birth date
- `education`: Education level
- `experience_years`: Years of experience
- `current_position`: Current job title
- `bio`: User biography
- `updated_at`: Last update timestamp

### User Skills Table
- `id`: Primary key
- `user_id`: Foreign key to users
- `skill_name`: Name of the skill
- `proficiency_level`: Skill proficiency

### Career Recommendations Table
- `id`: Primary key
- `user_id`: Foreign key to users
- `skill`: Skill used for recommendation
- `interest`: Interest used for recommendation
- `recommended_career`: AI recommendation result
- `created_at`: Recommendation timestamp

> **Note:** The SQLite database (`career_ai.db`) is created locally when the application runs. It is excluded from this public repository to protect user account information.

## 🤖 Machine Learning Model

The application uses a **Decision Tree Classifier** trained on user skills and interests to predict suitable career paths.

### Current Career Paths
- Data Scientist
- Software Developer
- UI/UX Designer
- Marketing Manager
- Data Analyst

### Expanding the Model
To add more career paths, update the `dataset.csv` file:
```csv
Skills,Interest,Career
Python,AI,Data Scientist
Java,Software,Software Developer
Design,Creativity,UI UX Designer
Business,Communication,Marketing Manager
Data Analysis,AI,Data Analyst
```

## 🎨 Customization

### Changing Colors
Edit `/static/css/style.css` and modify the CSS variables:
```css
:root {
    --primary-color: #4f46e5;
    --secondary-color: #06b6d4;
    --success-color: #10b981;
    /* ... more colors */
}
```

### Adding New Features
1. Add routes in `app.py`
2. Create corresponding HTML templates
3. Update navigation in templates
4. Add any required database tables

## 🔒 Security Features

- **Password Hashing**: Passwords are hashed using Werkzeug security
- **Session Management**: Secure session handling with Flask sessions
- **SQL Injection Protection**: Parameterized queries prevent SQL injection
- **Authentication Required**: Protected routes check for logged-in users

## 🚀 Deployment Tips

### For Production

1. **Secret Key:** Store the Flask secret key in an environment variable instead of hardcoding it in `app.py`.
2. **Debug Mode:** Set DEBUG to False in production.
3. **Database:** Use a production-ready database such as PostgreSQL.
4. **Web Server:** Use a production server such as Gunicorn or uWSGI.
5. **HTTPS:** Enable HTTPS to secure communication between users and the application.

## 📝 Usage Guide

### First Time Users
1. Click "Register here" on the login page
2. Fill in your full name, email, and password
3. Click "Create Account"
4. Login with your credentials
5. Complete your profile information
6. Add your skills with proficiency levels
7. Get your first career recommendation

### Getting Recommendations
1. Navigate to "Get Recommendation" from the navigation menu
2. Select your primary skill from the dropdown
3. Choose your area of interest
4. Click "Get My Career Recommendation"
5. View your personalized career suggestion
6. Review the career description and next steps
7. Get another recommendation or return to dashboard

### Managing Your Profile
- Update personal information anytime from the Profile page
- Add new skills as you learn them
- Track your career exploration history on the dashboard

## 🐛 Troubleshooting

### Database Errors
- Delete `career_ai.db` and restart the app to recreate the database

### Import Errors
- Make sure all requirements are installed: `pip install -r requirements.txt`

### Port Already in Use
- Change the port in `app.py`: `app.run(debug=True, port=5001)`

## 🤝 Contributing

Feel free to fork this project and add your own enhancements:
- More career paths
- Advanced ML models
- Additional user features
- Enhanced UI components
- API integrations

## 📄 License

This project is open source and available for educational purposes.

## 👥 Support

For issues or questions:
- Check the troubleshooting section
- Review the code comments in `app.py`
- Examine the database schema above

## 🎯 Future Enhancements

Potential features to add:
- [ ] Email verification
- [ ] Password reset functionality
- [ ] Career path roadmaps
- [ ] Learning resource recommendations
- [ ] Job search integration
- [ ] Resume builder
- [ ] Skill assessment tests
- [ ] Career mentorship matching
- [ ] Industry trend analysis
- [ ] Salary predictions
- [ ] Mobile app version

---

**Built with ❤️ using Flask, Python, and Machine Learning**
