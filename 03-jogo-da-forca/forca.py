"""Jogo da forca — adivinhe a palavra antes de acabarem as tentativas.

Pratica: listas, conjuntos, dicionários, funções, laços,
tratamento de erros e leitura/escrita de arquivos (placar salvo).
Só usa a biblioteca padrão do Python. Rode com: python3 forca.py
"""

import json
import os
import random

PALAVRAS = [
    ("python", "linguagem de programação"),
    ("algoritmo", "sequência de passos para resolver um problema"),
    ("variavel", "guarda um valor na memória"),
    ("funcao", "bloco de código que pode ser reutilizado"),
    ("teclado", "você digita nele"),
    ("internet", "rede mundial de computadores"),
    ("banco de dados", "onde as informações ficam guardadas"),
    ("compilador", "transforma código em programa executável"),
]

MAX_ERROS = 6
ARQUIVO_PLACAR = os.path.join(os.path.dirname(__file__), "placar.json")


def carregar_placar():
    """Lê o placar salvo em arquivo. Se não existir, começa zerado."""
    try:
        with open(ARQUIVO_PLACAR, encoding="utf-8") as arquivo:
            placar = json.load(arquivo)
        return {"vitorias": int(placar.get("vitorias", 0)),
                "derrotas": int(placar.get("derrotas", 0))}
    except (FileNotFoundError, ValueError, KeyError):
        return {"vitorias": 0, "derrotas": 0}


def salvar_placar(placar):
    """Salva o placar em arquivo para não perder entre as partidas."""
    with open(ARQUIVO_PLACAR, "w", encoding="utf-8") as arquivo:
        json.dump(placar, arquivo)


def mostrar_palavra(palavra, letras_certas):
    """Monta a palavra com '_' nas letras que ainda não foram adivinhadas."""
    return " ".join(letra if letra in letras_certas or letra == " " else "_"
                    for letra in palavra)


def pedir_letra(letras_tentadas):
    """Pede uma letra e só aceita uma letra válida que ainda não foi tentada."""
    while True:
        entrada = input("Digite uma letra: ").strip().lower()
        if len(entrada) != 1 or not entrada.isalpha():
            print("Digite só uma letra, por favor.")
        elif entrada in letras_tentadas:
            print(f"Você já tentou '{entrada}'. Tente outra.")
        else:
            return entrada


def jogar_rodada():
    """Uma partida completa. Devolve True se o jogador venceu."""
    palavra, dica = random.choice(PALAVRAS)
    letras_certas = set()
    letras_tentadas = set()
    erros = 0

    print(f"\nDica: {dica}")
    while erros < MAX_ERROS:
        print(f"\nPalavra: {mostrar_palavra(palavra, letras_certas)}")
        print(f"Erros: {erros}/{MAX_ERROS} | Tentadas: "
              f"{', '.join(sorted(letras_tentadas)) or 'nenhuma'}")

        letra = pedir_letra(letras_tentadas)
        letras_tentadas.add(letra)

        if letra in palavra:
            letras_certas.add(letra)
            print(f"Boa! A letra '{letra}' está na palavra.")
        else:
            erros += 1
            print(f"A letra '{letra}' não está na palavra.")

        if all(letra in letras_certas or letra == " " for letra in palavra):
            print(f"\nVocê venceu! A palavra era '{palavra}'.")
            return True

    print(f"\nFim de jogo! A palavra era '{palavra}'.")
    return False


def main():
    placar = carregar_placar()
    print("=== Jogo da Forca ===")
    print(f"Placar: {placar['vitorias']} vitórias, "
          f"{placar['derrotas']} derrotas")

    while True:
        if jogar_rodada():
            placar["vitorias"] += 1
        else:
            placar["derrotas"] += 1
        salvar_placar(placar)
        print(f"Placar: {placar['vitorias']} vitórias, "
              f"{placar['derrotas']} derrotas")

        if input("\nJogar de novo? (s/n): ").strip().lower() != "s":
            print("Até a próxima!")
            break


if __name__ == "__main__":
    main()
