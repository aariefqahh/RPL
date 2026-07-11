from django.db import models
from django.urls import reverse


class UMKM(models.Model):
    """Entitas UMKM (induk dari Pengguna, Aset Data, Perangkat)."""
    id_umkm = models.AutoField(primary_key=True)
    nama_umkm = models.CharField(max_length=150)
    sektor_usaha = models.CharField(max_length=100)
    alamat = models.TextField()

    class Meta:
        verbose_name = "UMKM"
        verbose_name_plural = "UMKM"
        ordering = ['nama_umkm']

    def __str__(self):
        return self.nama_umkm


class Pengguna(models.Model):
    """Entitas Pengguna. Relasi: UMKM 1—N Pengguna (memiliki)."""

    class Peran(models.TextChoices):
        ADMIN = 'Admin', 'Admin'
        OWNER = 'Owner', 'Owner / Pemilik'
        STAF = 'Staf', 'Staf'
        IT = 'IT Support', 'IT Support'

    id_pengguna = models.AutoField(primary_key=True)
    umkm = models.ForeignKey(
        UMKM, on_delete=models.CASCADE,
        related_name='daftar_pengguna', verbose_name='UMKM',
        db_column='id_umkm'
    )
    nama = models.CharField(max_length=150)
    peran = models.CharField(max_length=50, choices=Peran.choices, default=Peran.STAF)
    email = models.EmailField(unique=True)
    password_hash = models.CharField(
        max_length=255,
        help_text="Simpan hash password, jangan pernah simpan plaintext."
    )

    class Meta:
        verbose_name = "Pengguna"
        verbose_name_plural = "Pengguna"
        ordering = ['nama']

    def __str__(self):
        return f"{self.nama} ({self.peran})"


class AsetData(models.Model):
    """Entitas Aset Data. Relasi: UMKM 1—N Aset Data (menyimpan)."""

    class Sensitivitas(models.TextChoices):
        RENDAH = 'Rendah', 'Rendah'
        SEDANG = 'Sedang', 'Sedang'
        TINGGI = 'Tinggi', 'Tinggi'
        SANGAT_TINGGI = 'Sangat Tinggi', 'Sangat Tinggi'

    id_data = models.AutoField(primary_key=True)
    umkm = models.ForeignKey(
        UMKM, on_delete=models.CASCADE,
        related_name='daftar_aset_data', verbose_name='UMKM',
        db_column='id_umkm'
    )
    nama_data = models.CharField(max_length=150)
    jenis_data = models.CharField(max_length=100, help_text="Contoh: Data Pelanggan, Data Keuangan, dll.")
    tingkat_sensitivitas = models.CharField(
        max_length=20, choices=Sensitivitas.choices, default=Sensitivitas.SEDANG
    )

    class Meta:
        verbose_name = "Aset Data"
        verbose_name_plural = "Aset Data"
        ordering = ['nama_data']

    def __str__(self):
        return self.nama_data


class LogAkses(models.Model):
    """Entitas Log Akses. Relasi: Pengguna 1—N Log (melakukan), Aset Data 1—N Log (dicatat_pada)."""
    id_log = models.AutoField(primary_key=True)
    pengguna = models.ForeignKey(
        Pengguna, on_delete=models.CASCADE,
        related_name='daftar_log_akses', verbose_name='Pengguna',
        db_column='id_pengguna'
    )
    data = models.ForeignKey(
        AsetData, on_delete=models.CASCADE,
        related_name='daftar_log_akses', verbose_name='Aset Data',
        db_column='id_data'
    )
    waktu_akses = models.DateTimeField()
    jenis_aktivitas = models.CharField(max_length=100, help_text="Contoh: Login, Unduh, Ubah, Hapus.")

    class Meta:
        verbose_name = "Log Akses"
        verbose_name_plural = "Log Akses"
        ordering = ['-waktu_akses']

    def __str__(self):
        return f"{self.pengguna} - {self.jenis_aktivitas} ({self.waktu_akses:%Y-%m-%d %H:%M})"


class Perangkat(models.Model):
    """Entitas Perangkat. Relasi: UMKM 1—N Perangkat (memiliki), Pengguna 1—N Perangkat (menggunakan)."""

    class StatusKeamanan(models.TextChoices):
        AMAN = 'Aman', 'Aman'
        PERLU_UPDATE = 'Perlu Update', 'Perlu Update'
        BERISIKO = 'Berisiko', 'Berisiko'

    id_perangkat = models.AutoField(primary_key=True)
    umkm = models.ForeignKey(
        UMKM, on_delete=models.CASCADE,
        related_name='daftar_perangkat', verbose_name='UMKM',
        db_column='id_umkm'
    )
    pengguna = models.ForeignKey(
        Pengguna, on_delete=models.CASCADE,
        related_name='daftar_perangkat', verbose_name='Pengguna',
        db_column='id_pengguna'
    )
    jenis_perangkat = models.CharField(max_length=100, help_text="Contoh: Laptop, Server, HP, POS.")
    status_keamanan = models.CharField(
        max_length=20, choices=StatusKeamanan.choices, default=StatusKeamanan.AMAN
    )

    class Meta:
        verbose_name = "Perangkat"
        verbose_name_plural = "Perangkat"
        ordering = ['jenis_perangkat']

    def __str__(self):
        return f"{self.jenis_perangkat} - {self.pengguna}"


class KontrolKeamanan(models.Model):
    """Entitas Kontrol Keamanan. Relasi: Aset Data 1—N Kontrol Keamanan (dilindungi_oleh)."""
    id_kontrol = models.AutoField(primary_key=True)
    data = models.ForeignKey(
        AsetData, on_delete=models.CASCADE,
        related_name='daftar_kontrol_keamanan', verbose_name='Aset Data',
        db_column='id_data'
    )
    jenis_kontrol = models.CharField(max_length=100, help_text="Contoh: Enkripsi, Firewall, 2FA.")
    deskripsi = models.TextField(blank=True)
    status = models.CharField(max_length=50, default='Aktif')

    class Meta:
        verbose_name = "Kontrol Keamanan"
        verbose_name_plural = "Kontrol Keamanan"
        ordering = ['jenis_kontrol']

    def __str__(self):
        return f"{self.jenis_kontrol} ({self.data})"


class Backup(models.Model):
    """Entitas Backup. Relasi: Aset Data 1—N Backup (dicadangkan_ke)."""

    class Status(models.TextChoices):
        BERHASIL = 'Berhasil', 'Berhasil'
        GAGAL = 'Gagal', 'Gagal'
        TERJADWAL = 'Terjadwal', 'Terjadwal'

    id_backup = models.AutoField(primary_key=True)
    data = models.ForeignKey(
        AsetData, on_delete=models.CASCADE,
        related_name='daftar_backup', verbose_name='Aset Data',
        db_column='id_data'
    )
    tanggal_backup = models.DateField()
    lokasi_backup = models.CharField(max_length=150, help_text="Contoh: Cloud, Hard Disk Eksternal.")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.TERJADWAL)

    class Meta:
        verbose_name = "Backup"
        verbose_name_plural = "Backup"
        ordering = ['-tanggal_backup']

    def __str__(self):
        return f"Backup {self.data} - {self.tanggal_backup}"


class Ancaman(models.Model):
    """Entitas Ancaman."""

    class TingkatRisiko(models.TextChoices):
        RENDAH = 'Rendah', 'Rendah'
        SEDANG = 'Sedang', 'Sedang'
        TINGGI = 'Tinggi', 'Tinggi'
        KRITIS = 'Kritis', 'Kritis'

    id_ancaman = models.AutoField(primary_key=True)
    jenis_ancaman = models.CharField(max_length=100, help_text="Contoh: Malware, Phishing, Ransomware.")
    tingkat_risiko = models.CharField(
        max_length=20, choices=TingkatRisiko.choices, default=TingkatRisiko.SEDANG
    )

    class Meta:
        verbose_name = "Ancaman"
        verbose_name_plural = "Ancaman"
        ordering = ['jenis_ancaman']

    def __str__(self):
        return f"{self.jenis_ancaman} ({self.tingkat_risiko})"


class Insiden(models.Model):
    """Entitas Insiden. Relasi: Aset Data 1—N Insiden (mengalami), Ancaman 1—N Insiden (menyebabkan)."""

    class StatusPenanganan(models.TextChoices):
        BARU = 'Baru', 'Baru'
        DALAM_PROSES = 'Dalam Proses', 'Dalam Proses'
        SELESAI = 'Selesai', 'Selesai'

    id_insiden = models.AutoField(primary_key=True)
    data = models.ForeignKey(
        AsetData, on_delete=models.CASCADE,
        related_name='daftar_insiden', verbose_name='Aset Data',
        db_column='id_data'
    )
    ancaman = models.ForeignKey(
        Ancaman, on_delete=models.CASCADE,
        related_name='daftar_insiden', verbose_name='Ancaman',
        db_column='id_ancaman'
    )
    tanggal = models.DateField()
    status_penanganan = models.CharField(
        max_length=20, choices=StatusPenanganan.choices, default=StatusPenanganan.BARU
    )

    class Meta:
        verbose_name = "Insiden"
        verbose_name_plural = "Insiden"
        ordering = ['-tanggal']

    def __str__(self):
        return f"Insiden {self.data} - {self.ancaman} ({self.tanggal})"
