from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('tambah/<str:entitas>/', views.tambah_data, name='tambah_data'),
    path('hapus/<str:entitas>/<int:pk>/', views.hapus_data, name='hapus_data'),
]
