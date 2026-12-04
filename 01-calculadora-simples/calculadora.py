"""Calculadora simples em Python.

Projeto 01 — pratica funções, entrada do usuário, laços e
tratamento de erros (divisão por zero e valores inválidos).

Como rodar:
    python3 calculadora.py
"""


def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("Não é possível dividir por zero.")
    return a / b


OPERACOES = {
    "1": ("Somar", somar, "+"),
    "2": ("Subtrair", subtrair, "-"),
    "3": ("Multiplicar", multiplicar, "*"),
    "4": ("Dividir", dividir, "/"),
}


def ler_numero(texto):
    while True:
        try:
            return float(input(texto))
        except ValueError:
            print("Valor inválido. Digite um número, por exemplo: 12.5")


def main():
    print("=== Calculadora simples ===")
    while True:
        print("\nEscolha uma operação:")
        for codigo, (nome, _, _) in OPERACOES.items():
            print(f"  {codigo} - {nome}")
        print("  0 - Sair")

        escolha = input("Opção: ").strip()
        if escolha == "0":
            print("Até mais!")
            break
        if escolha not in OPERACOES:
            print("Opção inválida, tente novamente.")
            continue

        nome, funcao, simbolo = OPERACOES[escolha]
        a = ler_numero("Primeiro número: ")
        b = ler_numero("Segundo número: ")
        try:
            resultado = funcao(a, b)
        except ValueError as erro:
            print(f"Erro: {erro}")
            continue
        print(f"\nResultado: {a} {simbolo} {b} = {resultado}")


if __name__ == "__main__":
    main()
