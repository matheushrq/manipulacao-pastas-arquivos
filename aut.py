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

arquivos_baguncados = os.listdir(pasta_baguncada)

for arquivo in arquivos_baguncados:
    extensao = arquivo.split(".")[-1].lower() # [-1] pega o último elemento da lista, que é a extensão do arquivo

    if extensao == 'pdf':
        destino = os.path.join(pasta_organizada, 'PDFs', arquivo)
    elif extensao in ['jpg', 'jpeg', 'png', 'gif']:
        destino = os.path.join(pasta_organizada, 'Imagens', arquivo)
    elif extensao in ['xls', 'xlsx', 'csv']:
        destino = os.path.join(pasta_organizada, 'Planilhas', arquivo)
    elif extensao in ['txt', 'doc', 'docx']:
        destino = os.path.join(pasta_organizada, 'Textos', arquivo)
    elif extensao == 'zip':
        destino = os.path.join(pasta_organizada, 'ZIPs', arquivo)
    else:
        destino = os.path.join(pasta_organizada, 'Outros', arquivo)

    shutil.move(os.path.join(pasta_baguncada, arquivo), destino)

print("Arquivos organizados com sucesso!")

# para arquivos zipados
pasta_zip = os.path.join(pasta_organizada, 'ZIPs')
arquivos_zip = os.listdir(pasta_zip)

for arquivo in arquivos_zip:
    if arquivo.endswith('.zip'):
        caminho_zip = os.path.join(pasta_zip, arquivo)
        with ZipFile(caminho_zip, 'r') as zip_ref:
            zip_ref.extractall(pasta_zip)
        os.remove(caminho_zip)  # Remove o arquivo zip após a extração
    print("Arquivos zipados extraídos com sucesso!")