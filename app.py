from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 👇 Kabir login credentials
USERNAME = "kabir"
PASSWORD = "1234"   # (you can change this)

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form['username']
        pwd = request.form['password']

        if user == USERNAME and pwd == PASSWORD:
            return redirect(url_for('dashboard'))
        else:
            return "Invalid Credentials ❌"

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return "<h1>Welcome Kabir 🎉</h1>"

if __name__ == '__main__':
    app.run(debug=True)