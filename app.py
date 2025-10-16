from flask import Flask, session, redirect, render_template
from auth.routes import auth_bp
from attendance.face_attendance import run_attendance

app = Flask(__name__)
app.secret_key = 'supersecretkey'
app.register_blueprint(auth_bp)

@app.route('/')
def home():
    return redirect('/login')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/login')
    return render_template('dashboard.html', user=session['user'])

@app.route('/attendance')
def attendance():
    if 'user' not in session:
        return redirect('/login')
    run_attendance()
    return redirect('/dashboard')

if __name__ == '__main__':
    app.run(debug=True)