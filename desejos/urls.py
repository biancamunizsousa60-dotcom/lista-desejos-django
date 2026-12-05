from django.urls import path, include
from . import views

urlpatterns = [
    path('accounts/', include('allauth.urls')),
    # Coloque aqui apenas as rotas das views do app desejos, por exemplo:
    # path('', views.index, name='index'),
]