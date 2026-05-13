from flask import Flask, render_template, request, redirect
from pymongo import MongoClient

app = Flask(__name__)

# Koneksi MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["sistem_akademik"]

# Collection
mahasiswa = db["mahasiswa"]
dosen = db["dosen"]
matakuliah = db["matakuliah"]
kelas = db["kelas"]
jadwal = db["jadwal"]


# =========================
# HALAMAN UTAMA
# =========================
@app.route('/')
def index():

    data_mahasiswa = list(mahasiswa.find())
    data_dosen = list(dosen.find())
    data_matakuliah = list(matakuliah.find())
    data_kelas = list(kelas.find())
    data_jadwal = list(jadwal.find())

    return render_template(
        'index.html',
        mahasiswa=data_mahasiswa,
        dosen=data_dosen,
        matakuliah=data_matakuliah,
        kelas=data_kelas,
        jadwal=data_jadwal
    )


# =========================
# TAMBAH MAHASISWA
# =========================
@app.route('/tambah_mahasiswa', methods=['POST'])
def tambah_mahasiswa():

    data = {
        "nim": request.form['nim'],
        "nama": request.form['nama'],
        "jurusan": request.form['jurusan'],
        "semester": request.form['semester'],
        "alamat": request.form['alamat']
    }

    mahasiswa.insert_one(data)

    return redirect('/')


# =========================
# HAPUS MAHASISWA
# =========================
@app.route('/hapus_mahasiswa/<nim>')
def hapus_mahasiswa(nim):

    mahasiswa.delete_one({"nim": nim})

    return redirect('/')


# =========================
# TAMBAH DOSEN
# =========================
@app.route('/tambah_dosen', methods=['POST'])
def tambah_dosen():

    data = {
        "nidn": request.form['nidn'],
        "nama": request.form['nama'],
        "bidang": request.form['bidang'],
        "no_hp": request.form['no_hp']
    }

    dosen.insert_one(data)

    return redirect('/')


# =========================
# HAPUS DOSEN
# =========================
@app.route('/hapus_dosen/<nidn>')
def hapus_dosen(nidn):

    dosen.delete_one({"nidn": nidn})

    return redirect('/')


# =========================
# TAMBAH MATAKULIAH
# =========================
@app.route('/tambah_matakuliah', methods=['POST'])
def tambah_matakuliah():

    data = {
        "kode_mk": request.form['kode_mk'],
        "nama_mk": request.form['nama_mk'],
        "sks": request.form['sks']
    }

    matakuliah.insert_one(data)

    return redirect('/')


# =========================
# HAPUS MATAKULIAH
# =========================
@app.route('/hapus_matakuliah/<kode_mk>')
def hapus_matakuliah(kode_mk):

    matakuliah.delete_one({"kode_mk": kode_mk})

    return redirect('/')


# =========================
# TAMBAH KELAS
# =========================
@app.route('/tambah_kelas', methods=['POST'])
def tambah_kelas():

    data = {
        "kode_kelas": request.form['kode_kelas'],
        "nama_kelas": request.form['nama_kelas'],
        "kapasitas": request.form['kapasitas']
    }

    kelas.insert_one(data)

    return redirect('/')


# =========================
# HAPUS KELAS
# =========================
@app.route('/hapus_kelas/<kode_kelas>')
def hapus_kelas(kode_kelas):

    kelas.delete_one({"kode_kelas": kode_kelas})

    return redirect('/')


# =========================
# TAMBAH JADWAL
# =========================
@app.route('/tambah_jadwal', methods=['POST'])
def tambah_jadwal():

    data = {
        "hari": request.form['hari'],
        "jam": request.form['jam'],
        "matakuliah": request.form['matakuliah'],
        "dosen": request.form['dosen'],
        "kelas": request.form['kelas']
    }

    jadwal.insert_one(data)

    return redirect('/')


# =========================
# HAPUS JADWAL
# =========================
@app.route('/hapus_jadwal/<hari>')
def hapus_jadwal(hari):

    jadwal.delete_one({"hari": hari})

    return redirect('/')


# =========================
# RUN
# =========================
if __name__ == '__main__':
    app.run(debug=True)