from django import forms
from .models import (
    UMKM, Pengguna, AsetData, LogAkses, Perangkat,
    KontrolKeamanan, Backup, Ancaman, Insiden
)


class BootstrapModelForm(forms.ModelForm):
    """Base form: otomatis menambah class Bootstrap ke setiap field."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, (forms.CheckboxInput,)):
                widget.attrs.setdefault('class', 'form-check-input')
            elif isinstance(widget, (forms.Select, forms.SelectMultiple)):
                widget.attrs.setdefault('class', 'form-select')
            else:
                widget.attrs.setdefault('class', 'form-control')


class UMKMForm(BootstrapModelForm):
    class Meta:
        model = UMKM
        fields = ['nama_umkm', 'sektor_usaha', 'alamat']
        widgets = {
            'alamat': forms.Textarea(attrs={'rows': 2}),
        }


class PenggunaForm(BootstrapModelForm):
    class Meta:
        model = Pengguna
        fields = ['umkm', 'nama', 'peran', 'email', 'password_hash']
        widgets = {
            'password_hash': forms.PasswordInput(render_value=False),
        }
        labels = {
            'password_hash': 'Password',
        }

    def save(self, commit=True):
        """Hash password sederhana sebelum disimpan (demo). Untuk production
        gunakan django.contrib.auth.hashers.make_password."""
        from django.contrib.auth.hashers import make_password
        instance = super().save(commit=False)
        raw = self.cleaned_data.get('password_hash')
        if raw and not raw.startswith('pbkdf2_'):
            instance.password_hash = make_password(raw)
        if commit:
            instance.save()
        return instance


class AsetDataForm(BootstrapModelForm):
    class Meta:
        model = AsetData
        fields = ['umkm', 'nama_data', 'jenis_data', 'tingkat_sensitivitas']


class LogAksesForm(BootstrapModelForm):
    class Meta:
        model = LogAkses
        fields = ['pengguna', 'data', 'waktu_akses', 'jenis_aktivitas']
        widgets = {
            'waktu_akses': forms.DateTimeInput(attrs={'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M'),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['waktu_akses'].input_formats = ['%Y-%m-%dT%H:%M']


class PerangkatForm(BootstrapModelForm):
    class Meta:
        model = Perangkat
        fields = ['umkm', 'pengguna', 'jenis_perangkat', 'status_keamanan']


class KontrolKeamananForm(BootstrapModelForm):
    class Meta:
        model = KontrolKeamanan
        fields = ['data', 'jenis_kontrol', 'deskripsi', 'status']
        widgets = {
            'deskripsi': forms.Textarea(attrs={'rows': 2}),
        }


class BackupForm(BootstrapModelForm):
    class Meta:
        model = Backup
        fields = ['data', 'tanggal_backup', 'lokasi_backup', 'status']
        widgets = {
            'tanggal_backup': forms.DateInput(attrs={'type': 'date'}),
        }


class AncamanForm(BootstrapModelForm):
    class Meta:
        model = Ancaman
        fields = ['jenis_ancaman', 'tingkat_risiko']


class InsidenForm(BootstrapModelForm):
    class Meta:
        model = Insiden
        fields = ['data', 'ancaman', 'tanggal', 'status_penanganan']
        widgets = {
            'tanggal': forms.DateInput(attrs={'type': 'date'}),
        }
