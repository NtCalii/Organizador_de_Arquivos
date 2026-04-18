import PySimpleGUI as sg # interface grafica
from pathlib import Path # caminhos
import shutil # mover arquivos

# Mapeamento dos tipos de arquivos
TIPOS = {
    "Imagens": [".png", ".jpg", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt"],
    "Planilhas": [".xlsx", ".csv"],
    "Videos": [".mp4", ".mkv"],
    "Musicas": [".mp3", ".wav"],
    "Outros": []
}

# funcao para organizar
def organizar_pasta(caminho):
    caminho = Path(caminho)

    for arquivo in caminho.iterdir():
        if arquivo.is_file():
            movido = False

            for pasta, extensoes in TIPOS.items():
                if arquivo.suffix.lower() in extensoes:
                    destino = caminho / pasta
                    destino.mkdir(exist_ok=True)

                    novo_caminho = destino / arquivo.name

                    # Evita sobrescrever
                    contador = 1
                    while novo_caminho.exists():
                        novo_nome = f"{arquivo.stem}({contador}){arquivo.suffix}"
                        novo_caminho = destino / novo_nome
                        contador += 1

                    shutil.move(str(arquivo), str(novo_caminho))
                    movido = True
                    break

            # Se não encontrou o tipo → vai pra "Outros"
            if not movido:
                destino = caminho / "Outros"
                destino.mkdir(exist_ok=True)

                shutil.move(str(arquivo), str(destino / arquivo.name))


# Layout da interface
sg.theme("Dark")
layout = [
    [sg.Text("Selecione a pasta para organizar:")],
    [sg.Input(key="-PASTA-"), sg.FolderBrowse("Escolher")],
    [sg.Button("Organizar"), sg.Button("Sair")],
    [sg.Output(size=(60, 10))]
]

janela = sg.Window("Organizador de Arquivos", layout)

while True:
    evento, valores = janela.read()

    if evento in (sg.WINDOW_CLOSED, "Sair"):
        break

    if evento == "Organizar":
        pasta = valores["-PASTA-"]

        if pasta:
            print(f"\nOrganizando: {pasta}\n")
            organizar_pasta(pasta)
            print("✅ Organização concluída!\n")
        else:
            print("⚠️ Selecione uma pasta primeiro!\n")

janela.close()
