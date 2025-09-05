from flask import Flask, render_template, request, session, url_for, redirect
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'HarshKhushi'

@app.route('/')
def home():
    if 'user' in session:
        return render_template('index.html', username = session['user'])
    return redirect(url_for('login'))

db = {}

@app.route('/register', methods=["GET", 'POST'])
def register():
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')

        if username in db:
            return 'user already exist!', 400
        
        # store password securely (hashed)
        db[username] = generate_password_hash(password)
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')

        user_hased = db.get(username)

        if user_hased and check_password_hash(user_hased, password):
            session['user'] = username
            return redirect(url_for('home'))
        else:
            return redirect(url_for('login'))
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)