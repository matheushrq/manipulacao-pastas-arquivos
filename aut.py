import os
import shutil
from zipfile import ZipFile

# Obtém o diretório atual do projeto
pasta_projeto = os.getcwd()

pasta_baguncada = os.path.join(pasta_projeto, 'dados-baguncados')
pasta_organizada = os.path.join(pasta_projeto, 'dados-organizados')

# cria se não existir
if not os.path.exists(pasta_organizada):
    os.makedirs(pasta_organizada, exist_ok=True)

pastas = ['PDFs', 'Imagens', 'Planilhas', 'Textos', 'ZIPs', 'Outros']
for pasta in pastas:
    caminho_pasta = os.path.join(pasta_organizada, pasta)
    if not os.path.exists(caminho_pasta):
        os.makedirs(caminho_pasta, exist_ok=True)