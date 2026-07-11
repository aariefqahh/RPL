from django.contrib import admin
from .models import (
    UMKM, Pengguna, AsetData, LogAkses, Perangkat,
    KontrolKeamanan, Backup, Ancaman, Insiden
)


@admin.register(UMKM)
class UMKMAdmin(admin.ModelAdmin):
    list_display = ('id_umkm', 'nama_umkm', 'sektor_usaha', 'alamat')
    search_fields = ('nama_umkm', 'sektor_usaha')


@admin.register(Pengguna)
class PenggunaAdmin(admin.ModelAdmin):
    list_display = ('id_pengguna', 'nama', 'peran', 'email', 'umkm')
    list_filter = ('peran', 'umkm')
    search_fields = ('nama', 'email')


@admin.register(AsetData)
class AsetDataAdmin(admin.ModelAdmin):
    list_display = ('id_data', 'nama_data', 'jenis_data', 'tingkat_sensitivitas', 'umkm')
    list_filter = ('tingkat_sensitivitas', 'umkm')
    search_fields = ('nama_data', 'jenis_data')


@admin.register(LogAkses)
class LogAksesAdmin(admin.ModelAdmin):
    list_display = ('id_log', 'pengguna', 'data', 'waktu_akses', 'jenis_aktivitas')
    list_filter = ('jenis_aktivitas',)
    date_hierarchy = 'waktu_akses'


@admin.register(Perangkat)
class PerangkatAdmin(admin.ModelAdmin):
    list_display = ('id_perangkat', 'jenis_perangkat', 'status_keamanan', 'pengguna', 'umkm')
    list_filter = ('status_keamanan', 'umkm')


@admin.register(KontrolKeamanan)
class KontrolKeamananAdmin(admin.ModelAdmin):
    list_display = ('id_kontrol', 'jenis_kontrol', 'status', 'data')
    list_filter = ('status',)


@admin.register(Backup)
class BackupAdmin(admin.ModelAdmin):
    list_display = ('id_backup', 'data', 'tanggal_backup', 'lokasi_backup', 'status')
    list_filter = ('status',)
    date_hierarchy = 'tanggal_backup'


@admin.register(Ancaman)
class AncamanAdmin(admin.ModelAdmin):
    list_display = ('id_ancaman', 'jenis_ancaman', 'tingkat_risiko')
    list_filter = ('tingkat_risiko',)


@admin.register(Insiden)
class InsidenAdmin(admin.ModelAdmin):
    list_display = ('id_insiden', 'data', 'ancaman', 'tanggal', 'status_penanganan')
    list_filter = ('status_penanganan',)
    date_hierarchy = 'tanggal'
