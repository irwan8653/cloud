import os
from flask import Flask, request, redirect, url_for, render_template, flash
from werkzeug.utils import secure_filename

# Inisialisasi aplikasi Flask
app = Flask(__name__)

# Konfigurasi folder untuk menyimpan file yang diunggah
# __file__ adalah path ke file app.py ini
# os.path.dirname mengambil direktori dari path tersebut
# os.path.join menggabungkan direktori dengan nama folder 'static/uploads'
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static/uploads/')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 # Batas ukuran file 16 MB

# Memastikan folder untuk unggahan sudah ada, jika belum maka akan dibuat
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Ini adalah route utama untuk aplikasi kita
@app.route('/', methods=['GET', 'POST'])
def upload_file():
    # Jika metode request adalah POST (artinya pengguna mengirimkan data/form)
    if request.method == 'POST':
        # Memeriksa apakah ada 'file' dalam request yang dikirim
        if 'file' not in request.files:
            # Jika tidak ada, kembali ke halaman yang sama
            return redirect(request.url)
        
        file = request.files['file']
        
        # Jika pengguna tidak memilih file, browser mungkin mengirim
        # part kosong tanpa nama file.
        if file.filename == '':
            return redirect(request.url)
        
        # Jika file ada dan valid
        if file:
            # Mengamankan nama file untuk menghindari karakter berbahaya
            # Contoh: '../secret/file.txt' menjadi 'secret_file.txt'
            filename = secure_filename(file.filename)
            
            # Menggabungkan path folder upload dengan nama file yang aman
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # Menyimpan file ke lokasi yang ditentukan
            file.save(file_path)
            
            # Kembali ke halaman utama setelah berhasil mengunggah
            return redirect(url_for('upload_file'))

    # Jika metode request adalah GET (pengguna hanya membuka halaman)
    # Ambil daftar semua file yang ada di folder uploads
    try:
        files = os.listdir(app.config['UPLOAD_FOLDER'])
    except FileNotFoundError:
        files = []
        
    # Tampilkan halaman web (index.html) dan kirim daftar file ke dalamnya
    return render_template('index.html', files=files)

# Bagian ini memastikan server hanya berjalan jika script dieksekusi secara langsung
if __name__ == "__main__":
    # Menjalankan aplikasi web
    # host='0.0.0.0' membuat server bisa diakses dari perangkat lain di jaringan yang sama
    # debug=True akan otomatis me-restart server jika ada perubahan kode
    app.run(host='0.0.0.0', port=5000, debug=True)
