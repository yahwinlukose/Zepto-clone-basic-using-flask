from datetime import datetime
from flask import Flask, render_template
app = Flask(__name__)
@app.context_processor
def inject_global_variables():
    # 'now' will now be available in every template
    return dict(now=datetime.now())

@app.route('/')
def home():
    return render_template('home.html',title="Home Page")

@app.route('/about')
def about():
    return render_template('about.html',title="About Us")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    return render_template('contact.html',title="Contact Us")

@app.route('/login', methods=['GET', 'POST'])
def login():
    return render_template('login.html',title="Login")

@app.route('/register', methods=['GET', 'POST'])
def register():
    return render_template('register.html', title="Register")

@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    return render_template('forgot_password.html', title="Forgot Password")

@app.route('/base') 
def base():
    return render_template('base.html',title="Base Template")           

if __name__ == '__main__':
    app.run(debug=True) 

