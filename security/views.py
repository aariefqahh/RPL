from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import (
    UMKM, Pengguna, AsetData, LogAkses, Perangkat,
    KontrolKeamanan, Backup, Ancaman, Insiden
)
from .forms import (
    UMKMForm, PenggunaForm, AsetDataForm, LogAksesForm, PerangkatForm,
    KontrolKeamananForm, BackupForm, AncamanForm, InsidenForm
)

# Registry: slug -> (Model, Form, judul, anchor)
ENTITAS = {
    'umkm': (UMKM, UMKMForm, 'UMKM'),
    'pengguna': (Pengguna, PenggunaForm, 'Pengguna'),
    'aset_data': (AsetData, AsetDataForm, 'Aset Data'),
    'log_akses': (LogAkses, LogAksesForm, 'Log Akses'),
    'perangkat': (Perangkat, PerangkatForm, 'Perangkat'),
    'kontrol_keamanan': (KontrolKeamanan, KontrolKeamananForm, 'Kontrol Keamanan'),
    'backup': (Backup, BackupForm, 'Backup'),
    'ancaman': (Ancaman, AncamanForm, 'Ancaman'),
    'insiden': (Insiden, InsidenForm, 'Insiden'),
}


def home(request):
    """Halaman utama: menampilkan seluruh form input (langsung ke database)
    dan daftar data terbaru untuk tiap entitas."""
    context = {
        'forms': {slug: form_cls() for slug, (model, form_cls, judul) in ENTITAS.items()},
        'judul': {slug: judul for slug, (model, form_cls, judul) in ENTITAS.items()},
        'data': {
            slug: model.objects.all()[:10]
            for slug, (model, form_cls, judul) in ENTITAS.items()
        },
        'jumlah': {
            slug: model.objects.count()
            for slug, (model, form_cls, judul) in ENTITAS.items()
        },
    }
    return render(request, 'security/home.html', context)


@require_POST
def tambah_data(request, entitas):
    """View generik: memproses submit form apa pun dari halaman utama
    dan menyimpan langsung ke database."""
    if entitas not in ENTITAS:
        messages.error(request, "Jenis data tidak dikenali.")
        return redirect('home')

    model, form_cls, judul = ENTITAS[entitas]
    form = form_cls(request.POST)

    if form.is_valid():
        form.save()
        messages.success(request, f"Data {judul} berhasil disimpan ke database.")
        return redirect(f'/#{entitas}')
    else:
        # Re-render halaman utama dengan error ditampilkan pada form terkait
        context = {
            'forms': {slug: (form if slug == entitas else form_cls_())
                      for slug, (m, form_cls_, j) in ENTITAS.items()},
            'judul': {slug: j for slug, (m, f, j) in ENTITAS.items()},
            'data': {slug: m.objects.all()[:10] for slug, (m, f, j) in ENTITAS.items()},
            'jumlah': {slug: m.objects.count() for slug, (m, f, j) in ENTITAS.items()},
            'error_pada': entitas,
        }
        messages.error(request, f"Gagal menyimpan data {judul}. Periksa kembali isian Anda.")
        return render(request, 'security/home.html', context)


@require_POST
def hapus_data(request, entitas, pk):
    """Hapus satu baris data dari database berdasarkan entitas dan primary key."""
    if entitas not in ENTITAS:
        messages.error(request, "Jenis data tidak dikenali.")
        return redirect('home')

    model, form_cls, judul = ENTITAS[entitas]
    obj = get_object_or_404(model, pk=pk)
    obj.delete()
    messages.success(request, f"Data {judul} berhasil dihapus.")
    return redirect(f'/#{entitas}')
