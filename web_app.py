from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Data akun sementara sebelum tersambung ke PostgreSQL (di luar fungsi)
DUMMY_USERS = {
    '3434344': {'password': 'itesasemarang', 'role': 'admin', 'nama': 'Admin ITESA'},
    '202520262027': {'password': 'itesahebat', 'role': 'dosen', 'nama': 'Alya, S.Kom'},
}


@app.route('/')
def index():
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
@app.route('/admin/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        nidn = request.form.get('nidn', '').strip()
        password = request.form.get('password', '').strip()

        user = DUMMY_USERS.get(nidn)
        if user and user['password'] == password:
            if user['role'] == 'admin':
                return redirect(url_for('admin_beranda'))
            elif user['role'] == 'dosen':
                return redirect(url_for('dosen_beranda'))
        else:
            error = 'NIDN / ID atau Kata Sandi salah!'

    return render_template('admin/login.html', error=error)
@app.route('/admin/beranda')
def admin_beranda():
    # Data dummy sementara (nanti diganti query dari database.py)
    stats = {
        'total_mahasiswa': 45,
        'total_dosen': 10,
        'jadwal_hari_ini': 15,
        'laporan_kendala': 5,
    }
    laporan_kendala = [
        {'id': 1, 'nama': 'Halena Azalia', 'nim': '0493949932', 'prodi': 'RPL', 'status': 'Kendala'},
        {'id': 2, 'nama': 'Alin', 'nim': '0493949932', 'prodi': 'MR', 'status': 'Kendala'},
    ]
    absensi_terbaru = [
        {'nama': 'Halena Azalia', 'prodi': 'MR', 'tanggal': '12-04-2026', 'ruang': 'A1', 'waktu': '07:31'},
        {'nama': 'Alin', 'prodi': 'RPL', 'tanggal': '12-04-2026', 'ruang': 'Lab 1', 'waktu': '07:30'},
        {'nama': 'Lena', 'prodi': 'Statistika', 'tanggal': '12-04-2026', 'ruang': 'R1', 'waktu': '07:30'},
        {'nama': 'Salma Nurul', 'prodi': 'SA', 'tanggal': '12-04-2026', 'ruang': 'R1', 'waktu': '07:30'},
        {'nama': 'Bunga Saf', 'prodi': 'RPL', 'tanggal': '12-04-2026', 'ruang': 'R1', 'waktu': '07:30'},
    ]
    return render_template(
        'admin/beranda.html',
        active_page='beranda',
        stats=stats,
        laporan_kendala=laporan_kendala,
        absensi_terbaru=absensi_terbaru
    )

# Data dummy mahasiswa sementara (nanti diganti PostgreSQL)
DUMMY_MAHASISWA = [
    {'nama': 'Halena Azalia', 'nim': 'A320250026', 'prodi': 'RPL', 'tingkat': 'Semester 3', 'status': 'Aman'},
    {'nama': 'Alin', 'nim': 'A320250027', 'prodi': 'Statistika', 'tingkat': 'Semester 3', 'status': 'Aman'},
    {'nama': 'Lena', 'nim': 'A320250028', 'prodi': 'MR', 'tingkat': 'Semester 1', 'status': 'Aman'},
    {'nama': 'Salma Nurul', 'nim': 'A320250029', 'prodi': 'Statistika', 'tingkat': 'Semester 3', 'status': 'Kendala'},
]

@app.route('/admin/mahasiswa')
def admin_mahasiswa():
    return render_template(
        'admin/mahasiswa_list.html',
        active_page='mahasiswa',
        daftar_mahasiswa=DUMMY_MAHASISWA
    )

@app.route('/admin/mahasiswa/tambah', methods=['GET', 'POST'])
def admin_mahasiswa_tambah():
    if request.method == 'POST':
        # Sementara langsung balik ke list (nanti di sini kita simpan ke PostgreSQL & proses foto wajah)
        return redirect(url_for('admin_mahasiswa'))
    return render_template('admin/mahasiswa_form.html', active_page='mahasiswa', mode='tambah', mhs=None)

@app.route('/admin/mahasiswa/edit/<nim>', methods=['GET', 'POST'])
def admin_mahasiswa_edit(nim):
    mhs = next((m for m in DUMMY_MAHASISWA if m['nim'] == nim), None)
    if request.method == 'POST':
        return redirect(url_for('admin_mahasiswa'))
    return render_template('admin/mahasiswa_form.html', active_page='mahasiswa', mode='edit', mhs=mhs)

# Data dummy dosen sementara (nanti diganti PostgreSQL)
DUMMY_DOSEN = [
    {'nama': 'Auliya, S.Kom', 'nidn': '0493949932', 'email': 'auliya@itesa.ac.id'},
    {'nama': 'Nurul Huda', 'nidn': '0493949933', 'email': 'nurulhuda@itesa.ac.id'},
    {'nama': 'Alya, S.Kom', 'nidn': '0493949934', 'email': 'alya@itesa.ac.id'},
]

@app.route('/admin/dosen')
def admin_dosen():
    return render_template(
        'admin/dosen_list.html',
        active_page='dosen',
        daftar_dosen=DUMMY_DOSEN
    )

@app.route('/admin/dosen/tambah', methods=['GET', 'POST'])
def admin_dosen_tambah():
    if request.method == 'POST':
        return redirect(url_for('admin_dosen'))
    return render_template('admin/dosen_form.html', active_page='dosen', mode='tambah', dsn=None)

@app.route('/admin/dosen/edit/<nidn>', methods=['GET', 'POST'])
def admin_dosen_edit(nidn):
    dsn = next((d for d in DUMMY_DOSEN if d['nidn'] == nidn), None)
    if request.method == 'POST':
        return redirect(url_for('admin_dosen'))
    return render_template('admin/dosen_form.html', active_page='dosen', mode='edit', dsn=dsn)

DUMMY_ABSENSI = [
    {'id': 1, 'matkul': 'Matematika Diskrit', 'dosen': 'Auliya, S.Kom', 'semester': '1', 'tanggal': '12-04-2026', 'waktu': '08:40', 'kelas': 'R.Lab 1', 'total_mahasiswa': 50},
    {'id': 2, 'matkul': 'Kalkulus', 'dosen': 'Auliya, S.Kom', 'semester': '1', 'tanggal': '12-04-2026', 'waktu': '08:40', 'kelas': 'Ruang 2', 'total_mahasiswa': 45},
    {'id': 3, 'matkul': 'Kalkulus II', 'dosen': 'Nurul Huda', 'semester': '2, 4', 'tanggal': '12-04-2026', 'waktu': '08:40', 'kelas': 'Ruang 1', 'total_mahasiswa': 48},
    {'id': 4, 'matkul': 'Design Thinking', 'dosen': 'Alya, S.Kom', 'semester': '3', 'tanggal': '12-04-2026', 'waktu': '08:40', 'kelas': 'R.Lab 1', 'total_mahasiswa': 50},
]

DUMMY_DETAIL_KEHADIRAN = [
    {'nim': 'A320250026', 'nama': 'Halena Azalia', 'tingkat': '1', 'status': 'Hadir', 'waktu_absen': '08:40'},
    {'nim': 'A320250027', 'nama': 'Alin', 'tingkat': '1', 'status': 'Tidak Hadir', 'waktu_absen': ''},
    {'nim': 'A320250034', 'nama': 'Januar Arif Wicaksono', 'tingkat': '3', 'status': 'Hadir', 'waktu_absen': '08:40'},
    {'nim': 'A320250010', 'nama': 'Gavra Darius Ulul Albab', 'tingkat': '3', 'status': 'Hadir', 'waktu_absen': '08:40'},
]

DUMMY_NOTIFIKASI = [
    {'judul': 'Absensi Error!', 'waktu': '2 Menit yang lalu', 'pesan': 'Terjadi kendala pada Salma Nurul - MR. Data tidak dapat dikenali.'},
    {'judul': 'Absensi Error!', 'waktu': '5 Menit yang lalu', 'pesan': 'Terjadi kendala pada Salma Nurul - Statistika. Absen gagal.'},
    {'judul': 'Absensi Error!', 'waktu': '10 Menit yang lalu', 'pesan': 'Wajah tidak terdeteksi pada sesi kelas Lab 1.'},
]

@app.route('/admin/absensi')
def admin_absensi():
    return render_template(
        'admin/absensi_list.html',
        active_page='absensi',
        daftar_absensi=DUMMY_ABSENSI
    )

@app.route('/admin/absensi/<int:absensi_id>')
def admin_absensi_detail(absensi_id):
    info = next((a for a in DUMMY_ABSENSI if a['id'] == absensi_id), DUMMY_ABSENSI[0])
    return render_template(
        'admin/absensi_detail.html',
        active_page='absensi',
        info=info,
        detail_kehadiran=DUMMY_DETAIL_KEHADIRAN
    )

@app.route('/admin/notifikasi')
def admin_notifikasi():
    return render_template(
        'admin/notifikasi.html',
        active_page='',
        daftar_notifikasi=DUMMY_NOTIFIKASI
    )

@app.route('/dosen/beranda')
def dosen_beranda():
    stats = {
        'total_mahasiswa': 45,
        'hadir': 38,
        'tidak_hadir': 2,
    }
    return render_template('dosen/beranda.html', active_page='beranda', stats=stats)

DUMMY_JADWAL_DOSEN = [
    {'hari': 'Senin', 'waktu': '08.00 - 10.30', 'matkul': 'Perancangan Basis Data', 'semester': '3', 'ruang': 'Lab. 1'},
    {'hari': 'Rabu', 'waktu': '10.30 - 13.00', 'matkul': 'Machine Learning', 'semester': '5', 'ruang': 'Ruang 2'},
    {'hari': "Jum'at", 'waktu': '10.00 - 12.30', 'matkul': 'Design Thinking', 'semester': '3', 'ruang': 'Lab. 1'},
]

DUMMY_ABSENSI_DOSEN = [
    {'nim': 'A320250026', 'nama': 'Halena Azalia', 'matkul': 'Design Thinking', 'tanggal': '06-11-2026', 'waktu': '10:02', 'status': 'Hadir'},
    {'nim': 'A320250027', 'nama': 'Alin', 'matkul': 'Design Thinking', 'tanggal': '06-11-2026', 'waktu': '', 'status': 'Tidak Hadir'},
    {'nim': 'A320250034', 'nama': 'Januar Arif Wicaksono', 'matkul': 'Perancangan Basis Data', 'tanggal': '02-11-2026', 'waktu': '08:05', 'status': 'Hadir'},
    {'nim': 'A320250010', 'nama': 'Gavra Darius Ulul Albab', 'matkul': 'Machine Learning', 'tanggal': '04-11-2026', 'waktu': '10:33', 'status': 'Hadir'},
]

@app.route('/dosen/jadwal')
def dosen_jadwal():
    return render_template('dosen/jadwal.html', active_page='jadwal', daftar_jadwal=DUMMY_JADWAL_DOSEN)

@app.route('/dosen/mahasiswa')
def dosen_mahasiswa():
    return render_template('dosen/mahasiswa_list.html', active_page='mahasiswa', daftar_mahasiswa=DUMMY_MAHASISWA)

@app.route('/dosen/absensi')
def dosen_absensi():
    return render_template('dosen/absensi_list.html', active_page='absensi', daftar_absensi=DUMMY_ABSENSI_DOSEN)

@app.route('/kamera/live')
def kamera_live():
    matkul = request.args.get('matkul', 'Design Thinking')
    ruang = request.args.get('ruang', 'Lab. 1')
    durasi = int(request.args.get('durasi', 15))

    sesi = {
        'tanggal': "Jum'at, 06 November 2026",
        'jam': '10.00 WIB',
        'dosen': 'Alya, S.Kom',
        'matkul': f'{matkul} ({ruang})',
        'durasi': durasi
    }
    mahasiswa = {
        'nama': 'Halena Azalia Mirabel Firdiyanto',
        'nim': 'A320250026',
        'prodi': 'Rekayasa Perangkat Lunak',
        'tingkat': 'Semester 3'
    }
    return render_template('kamera/live_absensi.html', sesi=sesi, mahasiswa=mahasiswa)

@app.route('/pelaporan', methods=['GET', 'POST'])
def pelaporan():
    terkirim = False
    if request.method == 'POST':
        terkirim = True
    return render_template('pelaporan.html', terkirim=terkirim)

if __name__ == '__main__':
    app.run(debug=True, port=5000)