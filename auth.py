import os, csv
from flask import Blueprint, render_template, request, redirect, url_for, flash, make_response
from flask_jwt_extended import create_access_token, set_access_cookies, unset_jwt_cookies

auth_bp = Blueprint('auth', __name__)
USER_CSV = "users.csv"

# Helper to save user
def save_user_csv(name, email, password):
    file_exists = os.path.isfile(USER_CSV)
    with open(USER_CSV, 'a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['name', 'email', 'password'])
        writer.writerow([name, email, password])

# NEW IMPROVED HELPER: Using normal reader to avoid header issues
def get_user_csv(email):
    if not os.path.exists(USER_CSV): 
        return None
    with open(USER_CSV, 'r') as f:
        # Hum DictReader ki jagah normal reader use karenge taaki header ki tension na ho
        reader = csv.reader(f)
        next(reader, None)  # Pehli line (header) ko skip karne ke liye
        for row in reader:
            if len(row) >= 3:
                # row[1] email hai aur row[2] password
                if row[1].strip().lower() == email.strip().lower():
                    return {'name': row[0], 'email': row[1], 'password': row[2]}
    return None

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # strip() aur lower() logic added
        email = request.form.get('email').strip().lower()
        password = request.form.get('password').strip()
        
        print(f"DEBUG: Trying login for -> {email}") 
        
        user = get_user_csv(email)
        
        if user:
            print(f"DEBUG: User found! Checking password...")
            if user['password'] == password:
                access_token = create_access_token(identity=email)
                # Ensure 'index' exists in your main.py
                response = make_response(redirect(url_for('index'))) 
                set_access_cookies(response, access_token)
                return response
            else:
                print(f"DEBUG: Password mismatch! Entered: {password}, Found: {user['password']}")
        else:
            print("DEBUG: User not found in CSV logic!")
            
        flash("Invalid email or password.", "danger")
    return render_template('login.html')

# Signup routes
@auth_bp.route('/signup', methods=['GET', 'POST'])
@auth_bp.route('/register', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if get_user_csv(email):
            flash("Email already exists!", "warning")
        else:
            save_user_csv(name, email, password)
            flash("Signup successful! Please login.", "success")
            return redirect(url_for('auth.login'))
    
    return render_template('signup.html') 

@auth_bp.route('/logout')
def logout():
    response = make_response(redirect(url_for('auth.login')))
    unset_jwt_cookies(response)
    flash("Logged out successfully.", "info")
    return response