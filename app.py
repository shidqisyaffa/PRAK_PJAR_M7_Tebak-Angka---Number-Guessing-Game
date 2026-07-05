from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = 'rahasia-tebakan'

@app.route('/')
def index():
    if 'angka' not in session:
        session['angka'] = random.randint(1, 100)
    return render_template('index.html', pesan=None)

@app.route('/tebak', methods=['POST'])
def tebak():
    tebakan = int(request.form['tebakan'])
    angka = session.get('angka')
    pesan = ""

    if tebakan == angka:
        pesan = f'Selamat! Anda berhasil menebak angka {angka}'
        session.pop('angka')  # Reset agar generate baru nanti
    elif tebakan < angka:
        pesan = "Tebakan Anda terlalu rendah."
    else:
        pesan = "Tebakan Anda terlalu tinggi."
    return render_template('index.html', pesan=pesan)

@app.route('/reset')
def reset():
    session.pop('angka', None)  # Hapus angka jika ada
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)