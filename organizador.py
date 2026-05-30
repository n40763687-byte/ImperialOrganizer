import os
import shutil

PASTA = os.path.expanduser("~/Downloads")

categorias = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Musicas": [".mp3", ".wav", ".ogg"],
    "PDFs": [".pdf"],
    "ZIPs": [".zip", ".rar", ".7z"]
}

for arquivo in os.listdir(PASTA):
    caminho = os.path.join(PASTA, arquivo)

    if not os.path.isfile(caminho):
        continue

    extensao = os.path.splitext(arquivo)[1].lower()

    destino = "Outros"

    for pasta, extensoes in categorias.items():
        if extensao in extensoes:
            destino = pasta
            break

    pasta_destino = os.path.join(PASTA, destino)

    if not os.path.exists(pasta_destino):
        os.makedirs(pasta_destino)

    shutil.move(caminho, os.path.join(pasta_destino, arquivo))

print("Arquivos organizados com sucesso!")
