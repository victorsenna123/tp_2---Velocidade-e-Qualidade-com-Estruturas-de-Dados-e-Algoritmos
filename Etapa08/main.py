def contem_x(string):
    encontrou_x = False
    for c in string:
        if c == 'X':
            encontrou_x = True
    return encontrou_x


def contem_x_otimizado(string):
    """
    Versão otimizada:
    Retorna True imediatamente ao encontrar 'X',
    evitando percorrer o restante da string.
    """
    for c in string:
        if c == 'X':
            return True
    return False


if __name__ == "__main__":
    exemplos = [
        "ABCDE",
        "ABXCDE",
        "XXXXX",
        ""
    ]

    print("Original:")
    for s in exemplos:
        print(f"{s}: {contem_x(s)}")

    print("\nOtimizado:")
    for s in exemplos:
        print(f"{s}: {contem_x_otimizado(s)}")

    # --- ANÁLISE DE COMPLEXIDADE ---
    """
    Código original:
      - Percorre toda a string mesmo se encontrar 'X' no início.
      - Complexidade: O(N), onde N é o tamanho da string.
      - Espaço extra: O(1), apenas variáveis auxiliares.

    Otimização:
      - Retornar True imediatamente quando encontrar 'X'.
      - Complexidade no pior caso: O(N) (quando não existe 'X' ou está no final).
      - Melhor caso: O(1) (quando 'X' está na primeira posição).
      - Quantidade de passos total é reduzida nos casos em que 'X' aparece cedo na string.

    Conclusão:
      - Complexidade no pior caso não muda: O(N).
      - Passos totais podem ser reduzidos em alguns casos com a otimização.
    """
