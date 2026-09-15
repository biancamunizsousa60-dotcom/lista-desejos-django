import requests
from bs4 import BeautifulSoup

def extrair_dados_produto(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
    }
    
    dados = {
        'titulo': 'Produto sem título',
        'imagem_url': 'https://via.placeholder.com/300?text=Sem+Imagem'
    }

    try:
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Tenta pegar a tag meta og:title e og:image
            og_title = soup.find('meta', property='og:title')
            og_image = soup.find('meta', property='og:image')
            
            if og_title and og_title.get('content'):
                dados['titulo'] = og_title['content']
            elif soup.title:
                dados['titulo'] = soup.title.string.strip()

            if og_image and og_image.get('content'):
                dados['imagem_url'] = og_image['content']

    except Exception:
        pass

    return dados