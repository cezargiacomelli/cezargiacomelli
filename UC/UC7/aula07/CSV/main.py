from pathlib import Path
from funcoes import executar_menu, ler_filmes_csv

if __name__ == "__main__":
    classificacoes = ("L", "10", "12", "14", "16", "18")

    # Localiza o CSV junto a este arquivo, mesmo com o terminal em outra pasta.
    caminho_csv = Path(__file__).resolve().parent / "filmes.csv"

    try:
        filmes = ler_filmes_csv(caminho_csv, classificacoes)
    except FileNotFoundError:
        filmes = []

    executar_menu(filmes, classificacoes, caminho_csv)
