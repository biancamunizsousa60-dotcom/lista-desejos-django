from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Produto, Perfil
from .utils import extrair_dados_produto

def lista_desejos(request):
    # Obtém o tema escolhido (padrão 'rosa')
    tema = 'rosa'
    if request.user.is_authenticated:
        perfil, _ = Perfil.objects.get_or_create(usuario=request.user)
        tema = perfil.tema_preferido

    # Lista todos os produtos cadastrados
    produtos = Produto.objects.all().order_by('-criado_em')
    
    return render(request, 'desejos/index.html', {
        'produtos': produtos,
        'tema': tema
    })

@login_required
def adicionar_produto(request):
    if request.method == 'POST':
        url = request.POST.get('url_produto')
        if url:
            dados = extrair_dados_produto(url)
            Produto.objects.create(
                usuario=request.user,
                titulo=dados['titulo'],
                imagem_url=dados['imagem_url'],
                link_original=url
            )
    return redirect('lista_desejos')

@login_required
def mudar_tema(request, tema_nome):
    perfil, _ = Perfil.objects.get_or_create(usuario=request.user)
    perfil.tema_preferido = tema_nome
    perfil.save()
    return redirect('lista_desejos')