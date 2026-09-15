from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_desejos, name='lista_desejos'),
    path('adicionar/', views.adicionar_produto, name='adicionar_produto'),
    path('tema/<str:tema_nome>/', views.mudar_tema, name='mudar_tema'),
]