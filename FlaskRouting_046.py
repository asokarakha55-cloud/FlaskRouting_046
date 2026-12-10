from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/success/<name>')
def success(name):
    return 'welcome %s' % name

@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        user = request.form['nm']  # Mengambil input nama dari form
        return redirect(url_for('success', name=user))
    
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)