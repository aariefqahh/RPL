# Sistem Keamanan Data UMKM (Django)

Proyek Django ini dibuat berdasarkan **ERD Sistem Keamanan Data UMKM** dengan 9 entitas:

1. **UMKM** — data usaha
2. **Pengguna** — pengguna sistem milik suatu UMKM
3. **Aset Data** — data yang dimiliki/disimpan UMKM
4. **Log Akses** — riwayat akses pengguna terhadap aset data
5. **Perangkat** — perangkat milik UMKM yang digunakan pengguna
6. **Kontrol Keamanan** — mekanisme perlindungan pada aset data
7. **Backup** — riwayat pencadangan aset data
8. **Ancaman** — jenis-jenis ancaman keamanan
9. **Insiden** — kejadian insiden pada aset data akibat suatu ancaman

Relasi mengikuti ERD (semua one-to-many / FK, sesuai notasi crow's foot pada gambar):
UMKM → Pengguna, UMKM → Aset Data, UMKM → Perangkat, Pengguna → Perangkat,
Pengguna → Log Akses, Aset Data → Log Akses, Aset Data → Kontrol Keamanan,
Aset Data → Backup, Aset Data → Insiden, Ancaman → Insiden.

Halaman utama (`/`) menyediakan **form input untuk semua entitas** (dalam bentuk tab) yang
langsung menyimpan data ke database saat disubmit, lengkap dengan tabel daftar data dan
tombol hapus. Django Admin juga tersedia di `/admin/` untuk pengelolaan data secara penuh.

---

## 1. Persiapan (Wajib dilakukan sebelum menjalankan)

Proyek ini dibuat di lingkungan tanpa akses internet, sehingga **Django belum
terinstal** dan **migrasi belum pernah benar-benar dijalankan/diverifikasi**
oleh mesin sungguhan. Ikuti langkah di bawah dengan urut di komputer Anda.

### a. Buat virtual environment (disarankan)

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### b. Install dependency

```bash
pip install -r requirements.txt
```

### c. Jalankan migrasi database

Migrasi awal (`security/migrations/0001_initial.py`) sudah disediakan secara manual
mengikuti struktur `models.py`. Jalankan:

```bash
python manage.py makemigrations
python manage.py migrate
```

> `makemigrations` akan memastikan tidak ada migrasi tertinggal jika Anda mengubah model.
> Jika muncul migrasi baru bernama `0002_...`, itu normal — jalankan `migrate` lagi.

### d. Buat superuser (untuk login ke /admin/)

```bash
python manage.py createsuperuser
```

### e. Jalankan server

```bash
python manage.py runserver
```

Buka browser ke: **http://127.0.0.1:8000/** untuk halaman input data,
dan **http://127.0.0.1:8000/admin/** untuk Django Admin.

---

## 2. Struktur Proyek

```
umkm_security_django/
├── manage.py
├── requirements.txt
├── README.md
├── umkm_security/          # folder konfigurasi proyek
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── security/                # aplikasi utama (sesuai ERD)
    ├── models.py            # 9 model sesuai ERD
    ├── forms.py              # ModelForm untuk tiap entitas
    ├── views.py               # halaman utama + proses simpan/hapus
    ├── urls.py
    ├── admin.py                # registrasi ke Django Admin
    ├── migrations/
    │   └── 0001_initial.py
    ├── templates/security/
    │   ├── base.html
    │   └── home.html          # halaman utama dengan semua form input
    └── static/security/css/style.css
```

## 3. Alur Kerja Input Data

1. User membuka halaman utama (`/`).
2. Memilih tab entitas yang ingin diisi (contoh: "Aset Data").
3. Mengisi form dan klik **Simpan**.
4. Form dikirim (POST) ke `/tambah/<entitas>/`.
5. `views.tambah_data()` memvalidasi lalu menyimpan langsung ke database
   melalui `form.save()`.
6. User diarahkan kembali ke halaman utama dengan notifikasi sukses/gagal,
   dan tabel data ter-update otomatis (data diambil ulang dari database).

Untuk menghapus data, klik ikon tempat sampah pada baris tabel — ini mengirim
POST ke `/hapus/<entitas>/<id>/` yang menghapus baris tersebut dari database.

## 4. Catatan Keamanan & Praktik Baik

- Password pada form **Pengguna** di-hash otomatis menggunakan
  `django.contrib.auth.hashers.make_password` sebelum disimpan ke kolom
  `password_hash` — tidak pernah disimpan sebagai teks biasa.
- Validasi form dilakukan otomatis oleh Django `ModelForm` (tipe data, field
  wajib, foreign key harus valid, dsb) sehingga input tidak mudah menyebabkan
  error / data korup.
- CSRF protection Django aktif secara default pada semua form (`{% csrf_token %}`).
- `SECRET_KEY` pada `settings.py` masih nilai default untuk development —
  **wajib diganti** sebelum proyek ini digunakan di server production.

## 5. Menggunakan Database Lain (Opsional)

Secara default proyek memakai SQLite (file `db.sqlite3`, otomatis dibuat, tidak
perlu instalasi server database). Jika dosen/tugas mensyaratkan MySQL/PostgreSQL,
ganti bagian `DATABASES` di `umkm_security/settings.py`, misalnya untuk MySQL:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'nama_database',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

Lalu install driver: `pip install mysqlclient` (MySQL) atau `pip install psycopg2-binary` (PostgreSQL),
dan jalankan ulang `python manage.py migrate`.

## 6. Troubleshooting Umum

| Masalah | Penyebab / Solusi |
|---|---|
| `ModuleNotFoundError: No module named 'django'` | Belum `pip install -r requirements.txt`, atau virtualenv belum aktif |
| `no such table: security_umkm` | Belum menjalankan `python manage.py migrate` |
| Form gagal simpan tanpa pesan jelas | Cek pesan error di bawah tiap field pada halaman (validasi ditampilkan otomatis) |
| Error `UNIQUE constraint failed: security_pengguna.email` | Email pengguna harus unik, gunakan email lain |
| Ingin reset seluruh data | Hapus file `db.sqlite3`, lalu jalankan ulang `python manage.py migrate` |

---
Dibuat sebagai bantuan tugas RPL — silakan sesuaikan nama, penyimpanan sensitivitas,
atau tambahan validasi bisnis sesuai kebutuhan studi kasus Anda.
