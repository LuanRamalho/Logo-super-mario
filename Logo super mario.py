import requests
from PIL import Image
from io import BytesIO
import matplotlib.pyplot as plt

def exibir_logo_mario(url_imagem):
    """
    Baixa uma imagem de um URL usando 'requests', carrega com 'Pillow' e exibe com 'Matplotlib'.

    Args:
        url_imagem (str): O link direto (URL) para a imagem.
    """
    print(f"Tentando baixar a imagem do URL: {url_imagem}")

    try:
        # 1. Baixar a imagem usando requests
        response = requests.get(url_imagem)
        
        # Levanta um erro para códigos de status HTTP ruins (4XX ou 5XX)
        response.raise_for_status() 

        # 2. Carregar a imagem com Pillow a partir da memória (objeto BytesIO)
        imagem_bytes = BytesIO(response.content)
        imagem = Image.open(imagem_bytes)
        
        # 3. Converter para array para o Matplotlib
        # Matplotlib trabalha bem com arrays numpy (que é o que plt.imshow espera)
        imagem_array = imagem 
        
        # 4. Exibir a imagem usando Matplotlib
        plt.figure(figsize=(8, 6))
        plt.imshow(imagem_array)
        plt.title('Logo do Super Mario Bros')
        
        # Remove os eixos (ticks e labels) para uma exibição limpa da imagem
        plt.axis('off') 
        plt.show()

        print("A imagem foi carregada e exibida com sucesso!")

    except requests.exceptions.RequestException as e:
        print(f"\n❌ ERRO ao baixar ou processar o link: {e}")
        print("Verifique se o URL está correto e acessível.")
    except Exception as e:
        print(f"\n❌ ERRO inesperado: {e}")

# --- URL DA IMAGEM ---
# Substitua o placeholder abaixo pelo LINK DIRETO da imagem do logo do Super Mario
# Certifique-se de que é um link para o ARQUIVO (terminando em .png, .jpg, etc.)
URL_DO_LOGO = "https://fbi.cults3d.com/uploaders/13489060/illustration-file/f45fed93-42cc-4c3a-8678-7613b20612e1/super-mario-bros.jpg" 

# Chamada da função
exibir_logo_mario(URL_DO_LOGO)