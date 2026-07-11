import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='UMKM',
            fields=[
                ('id_umkm', models.AutoField(primary_key=True, serialize=False)),
                ('nama_umkm', models.CharField(max_length=150)),
                ('sektor_usaha', models.CharField(max_length=100)),
                ('alamat', models.TextField()),
            ],
            options={
                'verbose_name': 'UMKM',
                'verbose_name_plural': 'UMKM',
                'ordering': ['nama_umkm'],
            },
        ),
        migrations.CreateModel(
            name='Ancaman',
            fields=[
                ('id_ancaman', models.AutoField(primary_key=True, serialize=False)),
                ('jenis_ancaman', models.CharField(help_text='Contoh: Malware, Phishing, Ransomware.', max_length=100)),
                ('tingkat_risiko', models.CharField(choices=[('Rendah', 'Rendah'), ('Sedang', 'Sedang'), ('Tinggi', 'Tinggi'), ('Kritis', 'Kritis')], default='Sedang', max_length=20)),
            ],
            options={
                'verbose_name': 'Ancaman',
                'verbose_name_plural': 'Ancaman',
                'ordering': ['jenis_ancaman'],
            },
        ),
        migrations.CreateModel(
            name='Pengguna',
            fields=[
                ('id_pengguna', models.AutoField(primary_key=True, serialize=False)),
                ('nama', models.CharField(max_length=150)),
                ('peran', models.CharField(choices=[('Admin', 'Admin'), ('Owner', 'Owner / Pemilik'), ('Staf', 'Staf'), ('IT Support', 'IT Support')], default='Staf', max_length=50)),
                ('email', models.EmailField(max_length=254, unique=True)),
                ('password_hash', models.CharField(help_text='Simpan hash password, jangan pernah simpan plaintext.', max_length=255)),
                ('umkm', models.ForeignKey(db_column='id_umkm', on_delete=django.db.models.deletion.CASCADE, related_name='daftar_pengguna', to='security.umkm', verbose_name='UMKM')),
            ],
            options={
                'verbose_name': 'Pengguna',
                'verbose_name_plural': 'Pengguna',
                'ordering': ['nama'],
            },
        ),
        migrations.CreateModel(
            name='AsetData',
            fields=[
                ('id_data', models.AutoField(primary_key=True, serialize=False)),
                ('nama_data', models.CharField(max_length=150)),
                ('jenis_data', models.CharField(help_text='Contoh: Data Pelanggan, Data Keuangan, dll.', max_length=100)),
                ('tingkat_sensitivitas', models.CharField(choices=[('Rendah', 'Rendah'), ('Sedang', 'Sedang'), ('Tinggi', 'Tinggi'), ('Sangat Tinggi', 'Sangat Tinggi')], default='Sedang', max_length=20)),
                ('umkm', models.ForeignKey(db_column='id_umkm', on_delete=django.db.models.deletion.CASCADE, related_name='daftar_aset_data', to='security.umkm', verbose_name='UMKM')),
            ],
            options={
                'verbose_name': 'Aset Data',
                'verbose_name_plural': 'Aset Data',
                'ordering': ['nama_data'],
            },
        ),
        migrations.CreateModel(
            name='Perangkat',
            fields=[
                ('id_perangkat', models.AutoField(primary_key=True, serialize=False)),
                ('jenis_perangkat', models.CharField(help_text='Contoh: Laptop, Server, HP, POS.', max_length=100)),
                ('status_keamanan', models.CharField(choices=[('Aman', 'Aman'), ('Perlu Update', 'Perlu Update'), ('Berisiko', 'Berisiko')], default='Aman', max_length=20)),
                ('pengguna', models.ForeignKey(db_column='id_pengguna', on_delete=django.db.models.deletion.CASCADE, related_name='daftar_perangkat', to='security.pengguna', verbose_name='Pengguna')),
                ('umkm', models.ForeignKey(db_column='id_umkm', on_delete=django.db.models.deletion.CASCADE, related_name='daftar_perangkat', to='security.umkm', verbose_name='UMKM')),
            ],
            options={
                'verbose_name': 'Perangkat',
                'verbose_name_plural': 'Perangkat',
                'ordering': ['jenis_perangkat'],
            },
        ),
        migrations.CreateModel(
            name='LogAkses',
            fields=[
                ('id_log', models.AutoField(primary_key=True, serialize=False)),
                ('waktu_akses', models.DateTimeField()),
                ('jenis_aktivitas', models.CharField(help_text='Contoh: Login, Unduh, Ubah, Hapus.', max_length=100)),
                ('data', models.ForeignKey(db_column='id_data', on_delete=django.db.models.deletion.CASCADE, related_name='daftar_log_akses', to='security.asetdata', verbose_name='Aset Data')),
                ('pengguna', models.ForeignKey(db_column='id_pengguna', on_delete=django.db.models.deletion.CASCADE, related_name='daftar_log_akses', to='security.pengguna', verbose_name='Pengguna')),
            ],
            options={
                'verbose_name': 'Log Akses',
                'verbose_name_plural': 'Log Akses',
                'ordering': ['-waktu_akses'],
            },
        ),
        migrations.CreateModel(
            name='KontrolKeamanan',
            fields=[
                ('id_kontrol', models.AutoField(primary_key=True, serialize=False)),
                ('jenis_kontrol', models.CharField(help_text='Contoh: Enkripsi, Firewall, 2FA.', max_length=100)),
                ('deskripsi', models.TextField(blank=True)),
                ('status', models.CharField(default='Aktif', max_length=50)),
                ('data', models.ForeignKey(db_column='id_data', on_delete=django.db.models.deletion.CASCADE, related_name='daftar_kontrol_keamanan', to='security.asetdata', verbose_name='Aset Data')),
            ],
            options={
                'verbose_name': 'Kontrol Keamanan',
                'verbose_name_plural': 'Kontrol Keamanan',
                'ordering': ['jenis_kontrol'],
            },
        ),
        migrations.CreateModel(
            name='Backup',
            fields=[
                ('id_backup', models.AutoField(primary_key=True, serialize=False)),
                ('tanggal_backup', models.DateField()),
                ('lokasi_backup', models.CharField(help_text='Contoh: Cloud, Hard Disk Eksternal.', max_length=150)),
                ('status', models.CharField(choices=[('Berhasil', 'Berhasil'), ('Gagal', 'Gagal'), ('Terjadwal', 'Terjadwal')], default='Terjadwal', max_length=20)),
                ('data', models.ForeignKey(db_column='id_data', on_delete=django.db.models.deletion.CASCADE, related_name='daftar_backup', to='security.asetdata', verbose_name='Aset Data')),
            ],
            options={
                'verbose_name': 'Backup',
                'verbose_name_plural': 'Backup',
                'ordering': ['-tanggal_backup'],
            },
        ),
        migrations.CreateModel(
            name='Insiden',
            fields=[
                ('id_insiden', models.AutoField(primary_key=True, serialize=False)),
                ('tanggal', models.DateField()),
                ('status_penanganan', models.CharField(choices=[('Baru', 'Baru'), ('Dalam Proses', 'Dalam Proses'), ('Selesai', 'Selesai')], default='Baru', max_length=20)),
                ('ancaman', models.ForeignKey(db_column='id_ancaman', on_delete=django.db.models.deletion.CASCADE, related_name='daftar_insiden', to='security.ancaman', verbose_name='Ancaman')),
                ('data', models.ForeignKey(db_column='id_data', on_delete=django.db.models.deletion.CASCADE, related_name='daftar_insiden', to='security.asetdata', verbose_name='Aset Data')),
            ],
            options={
                'verbose_name': 'Insiden',
                'verbose_name_plural': 'Insiden',
                'ordering': ['-tanggal'],
            },
        ),
    ]
