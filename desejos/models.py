from django.db import models
from django.contrib.auth.models import User

class Perfil(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    tema_preferido = models.CharField(max_length=20, default='rosa')

    def __str__(self):
        return f"Perfil de {self.usuario.username}"

class Produto(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=255)
    imagem_url = models.URLField(max_length=500)
    link_original = models.URLField(max_length=500)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo