from flask import Flask, redirect, url_for, request, render_template

app = Flask(__name__)

# Route utama ('/') memanggil 'index.html' sesuai nama file di folder templates
@app.route('/')
def index():
    return render_template('index.html')

# Route untuk menampilkan halaman selamat datang
@app.route('/success/<name>')
def success(name):
    return 'welcome %s' % name

# Route login untuk memproses data form (POST) atau menampilkan form (GET)
@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        user = request.form['nm']  # Mengambil input nama dari form
        return redirect(url_for('success', name=user))
    
    # Jika diakses langsung via GET, tampilkan kembali index.html
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)