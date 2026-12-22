import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Database initialization
def init_db():
    conn = sqlite3.connect('career_ai.db')
    c = conn.cursor()
    
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  email TEXT UNIQUE NOT NULL,
                  password TEXT NOT NULL,
                  full_name TEXT,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    
    # User profiles table
    c.execute('''CREATE TABLE IF NOT EXISTS profiles
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER,
                  phone TEXT,
                  date_of_birth TEXT,
                  education TEXT,
                  experience_years INTEGER,
                  current_position TEXT,
                  bio TEXT,
                  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  FOREIGN KEY (user_id) REFERENCES users(id))''')
    
    # Skills table
    c.execute('''CREATE TABLE IF NOT EXISTS user_skills
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER,
                  skill_name TEXT,
                  proficiency_level TEXT,
                  FOREIGN KEY (user_id) REFERENCES users(id))''')
    
    # Career recommendations history
    c.execute('''CREATE TABLE IF NOT EXISTS career_recommendations
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER,
                  skill TEXT,
                  interest TEXT,
                  recommended_career TEXT,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  FOREIGN KEY (user_id) REFERENCES users(id))''')
    
    # Improvement plans table
    c.execute('''CREATE TABLE IF NOT EXISTS improvement_plans
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER,
                  goal TEXT,
                  action_items TEXT,
                  timeline TEXT,
                  status TEXT DEFAULT 'in_progress',
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  FOREIGN KEY (user_id) REFERENCES users(id))''')
    
    # Portfolio/Projects table
    c.execute('''CREATE TABLE IF NOT EXISTS projects
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER,
                  title TEXT,
                  description TEXT,
                  technologies TEXT,
                  link TEXT,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  FOREIGN KEY (user_id) REFERENCES users(id))''')
    
    # Notifications table
    c.execute('''CREATE TABLE IF NOT EXISTS notifications
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER,
                  message TEXT,
                  type TEXT,
                  is_read INTEGER DEFAULT 0,
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  FOREIGN KEY (user_id) REFERENCES users(id))''')
    
    # Progress tracking table
    c.execute('''CREATE TABLE IF NOT EXISTS progress_tracking
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER,
                  metric_name TEXT,
                  metric_value REAL,
                  date DATE,
                  FOREIGN KEY (user_id) REFERENCES users(id))''')
    
    conn.commit()
    conn.close()

# Initialize ML Model
data = pd.read_csv("dataset.csv")
X = data[['Skills', 'Interest']]
y = data['Career']
X = pd.get_dummies(X)

model = DecisionTreeClassifier()
model.fit(X, y)

# Helper functions
def get_db_connection():
    conn = sqlite3.connect('career_ai.db')
    conn.row_factory = sqlite3.Row
    return conn

def get_user_by_email(email):
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
    conn.close()
    return user

def get_user_profile(user_id):
    conn = get_db_connection()
    profile = conn.execute('SELECT * FROM profiles WHERE user_id = ?', (user_id,)).fetchone()
    conn.close()
    return profile

def get_user_skills(user_id):
    conn = get_db_connection()
    skills = conn.execute('SELECT * FROM user_skills WHERE user_id = ?', (user_id,)).fetchall()
    conn.close()
    return skills

def get_career_history(user_id):
    conn = get_db_connection()
    history = conn.execute('SELECT * FROM career_recommendations WHERE user_id = ? ORDER BY created_at DESC LIMIT 10', 
                          (user_id,)).fetchall()
    conn.close()
    return history

def get_user_projects(user_id):
    conn = get_db_connection()
    projects = conn.execute('SELECT * FROM projects WHERE user_id = ? ORDER BY created_at DESC', 
                           (user_id,)).fetchall()
    conn.close()
    return projects

def get_improvement_plans(user_id):
    conn = get_db_connection()
    plans = conn.execute('SELECT * FROM improvement_plans WHERE user_id = ? ORDER BY created_at DESC', 
                        (user_id,)).fetchall()
    conn.close()
    return plans

def get_notifications(user_id, limit=5):
    conn = get_db_connection()
    notifications = conn.execute('SELECT * FROM notifications WHERE user_id = ? ORDER BY created_at DESC LIMIT ?', 
                                (user_id, limit)).fetchall()
    conn.close()
    return notifications

def get_skill_gaps(user_id, recommended_career):
    """Analyze skill gaps based on recommended career"""
    conn = get_db_connection()
    user_skills = conn.execute('SELECT skill_name FROM user_skills WHERE user_id = ?', 
                              (user_id,)).fetchall()
    conn.close()
    
    # Define required skills for different careers (sample data)
    career_skills = {
        'Data Scientist': ['Python', 'Machine Learning', 'Statistics', 'SQL', 'Deep Learning'],
        'Software Engineer': ['Programming', 'Data Structures', 'Algorithms', 'System Design'],
        'Business Analyst': ['Excel', 'SQL', 'Communication', 'Data Analysis'],
        'DevOps Engineer': ['Docker', 'Kubernetes', 'CI/CD', 'Cloud Computing'],
        'Web Developer': ['HTML', 'CSS', 'JavaScript', 'React', 'Node.js'],
    }
    
    user_skill_names = [skill['skill_name'] for skill in user_skills]
    required_skills = career_skills.get(recommended_career, [])
    
    missing_skills = [skill for skill in required_skills if skill not in user_skill_names]
    matching_skills = [skill for skill in required_skills if skill in user_skill_names]
    
    return {
        'missing': missing_skills,
        'matching': matching_skills,
        'total_required': len(required_skills),
        'completion_percentage': int((len(matching_skills) / len(required_skills) * 100)) if required_skills else 0
    }

# Routes
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        user = get_user_by_email(email)
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['user_email'] = user['email']
            session['user_name'] = user['full_name']
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        full_name = request.form['full_name']
        
        if get_user_by_email(email):
            flash('Email already registered', 'error')
            return redirect(url_for('register'))
        
        hashed_password = generate_password_hash(password)
        
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('INSERT INTO users (email, password, full_name) VALUES (?, ?, ?)',
                 (email, hashed_password, full_name))
        user_id = c.lastrowid
        
        # Create empty profile
        c.execute('INSERT INTO profiles (user_id) VALUES (?)', (user_id,))
        conn.commit()
        conn.close()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    profile = get_user_profile(user_id)
    skills = get_user_skills(user_id)
    history = get_career_history(user_id)
    projects = get_user_projects(user_id)
    plans = get_improvement_plans(user_id)
    notifications = get_notifications(user_id)
    
    # Calculate skill gaps if user has recommendations
    skill_gap_data = None
    if history:
        latest_career = history[0]['recommended_career']
        skill_gap_data = get_skill_gaps(user_id, latest_career)
    
    # Calculate profile completion
    profile_completion = 0
    if profile:
        fields = ['education', 'experience_years', 'current_position', 'bio', 'phone']
        filled_fields = sum(1 for field in fields if profile[field])
        profile_completion = int((filled_fields / len(fields)) * 100)
    
    return render_template('dashboard.html', 
                         profile=profile, 
                         skills=skills, 
                         history=history,
                         projects=projects,
                         plans=plans,
                         notifications=notifications,
                         skill_gap_data=skill_gap_data,
                         profile_completion=profile_completion)

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    
    if request.method == 'POST':
        conn = get_db_connection()
        c = conn.cursor()
        
        c.execute('''UPDATE profiles SET 
                    phone = ?, 
                    date_of_birth = ?, 
                    education = ?, 
                    experience_years = ?,
                    current_position = ?,
                    bio = ?,
                    updated_at = CURRENT_TIMESTAMP
                    WHERE user_id = ?''',
                 (request.form['phone'],
                  request.form['date_of_birth'],
                  request.form['education'],
                  request.form['experience_years'],
                  request.form['current_position'],
                  request.form['bio'],
                  user_id))
        
        conn.commit()
        conn.close()
        
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('profile'))
    
    user_profile = get_user_profile(user_id)
    return render_template('profile.html', profile=user_profile)

@app.route('/skills', methods=['GET', 'POST'])
def skills():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    
    if request.method == 'POST':
        skill_name = request.form['skill_name']
        proficiency = request.form['proficiency']
        
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('INSERT INTO user_skills (user_id, skill_name, proficiency_level) VALUES (?, ?, ?)',
                 (user_id, skill_name, proficiency))
        conn.commit()
        conn.close()
        
        flash('Skill added successfully!', 'success')
        return redirect(url_for('skills'))
    
    user_skills = get_user_skills(user_id)
    return render_template('skills.html', skills=user_skills)

@app.route('/delete_skill/<int:skill_id>')
def delete_skill(skill_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    conn.execute('DELETE FROM user_skills WHERE id = ? AND user_id = ?', 
                (skill_id, session['user_id']))
    conn.commit()
    conn.close()
    
    flash('Skill deleted successfully!', 'success')
    return redirect(url_for('skills'))

@app.route('/career_recommendation', methods=['GET', 'POST'])
def career_recommendation():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        skill = request.form['skill']
        interest = request.form['interest']
        
        input_data = pd.DataFrame([[skill, interest]], columns=['Skills', 'Interest'])
        input_data = pd.get_dummies(input_data)
        input_data = input_data.reindex(columns=X.columns, fill_value=0)
        
        result = model.predict(input_data)[0]
        
        # Save to history
        conn = get_db_connection()
        conn.execute('INSERT INTO career_recommendations (user_id, skill, interest, recommended_career) VALUES (?, ?, ?, ?)',
                    (session['user_id'], skill, interest, result))
        conn.commit()
        conn.close()
        
        return render_template('recommendation_result.html', 
                             career=result, 
                             skill=skill, 
                             interest=interest)
    
    return render_template('career_recommendation.html')

@app.route('/api/stats')
def api_stats():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    user_id = session['user_id']
    conn = get_db_connection()
    
    skills_count = conn.execute('SELECT COUNT(*) as count FROM user_skills WHERE user_id = ?', 
                               (user_id,)).fetchone()['count']
    recommendations_count = conn.execute('SELECT COUNT(*) as count FROM career_recommendations WHERE user_id = ?', 
                                        (user_id,)).fetchone()['count']
    
    conn.close()
    
    return jsonify({
        'skills_count': skills_count,
        'recommendations_count': recommendations_count
    })

@app.route('/add_project', methods=['POST'])
def add_project():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    conn.execute('INSERT INTO projects (user_id, title, description, technologies, link) VALUES (?, ?, ?, ?, ?)',
                (session['user_id'], request.form['title'], request.form['description'], 
                 request.form['technologies'], request.form.get('link', '')))
    conn.commit()
    conn.close()
    
    flash('Project added successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/delete_project/<int:project_id>')
def delete_project(project_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    conn.execute('DELETE FROM projects WHERE id = ? AND user_id = ?', 
                (project_id, session['user_id']))
    conn.commit()
    conn.close()
    
    flash('Project deleted successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/add_plan', methods=['POST'])
def add_plan():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    conn.execute('INSERT INTO improvement_plans (user_id, goal, action_items, timeline) VALUES (?, ?, ?, ?)',
                (session['user_id'], request.form['goal'], request.form['action_items'], 
                 request.form['timeline']))
    conn.commit()
    conn.close()
    
    flash('Improvement plan added successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/mark_notification_read/<int:notification_id>')
def mark_notification_read(notification_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = get_db_connection()
    conn.execute('UPDATE notifications SET is_read = 1 WHERE id = ? AND user_id = ?', 
                (notification_id, session['user_id']))
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
