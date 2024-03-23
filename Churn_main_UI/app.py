from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/signup.html')
def signup():
    return render_template('signup.html')

@app.route('/signin.html')
def signin():
    return render_template('signin.html')

@app.route('/prediction.html')
def prediction():
    return render_template('prediction.html')

@app.route('/upload.html')
def upload():
    return render_template('upload.html')

@app.route('/result.html')
def result():
    return render_template('result.html')


# Redirect from signup page to signin page
@app.route('/process_signup', methods=['POST'])
def process_signup():
    # Process signup data here if needed
    return redirect(url_for('signin'))

# Redirect from signup page to signin page when clicking "Already have an account? Sign In"
@app.route('/redirect_to_signin')
def redirect_to_signin():
    return redirect(url_for('signin'))

if __name__ == '__main__':
    app.run(debug=True)
