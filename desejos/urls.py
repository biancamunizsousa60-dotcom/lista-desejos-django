from django.urls import path, include
from . import views

urlpatterns = [
    path('accounts/', include('allauth.urls')),
    path('', views.index, name='index'),  # <-- Adicione esta linha (ajuste o nome da view)
]