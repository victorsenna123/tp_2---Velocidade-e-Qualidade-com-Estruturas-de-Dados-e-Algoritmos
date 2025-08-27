def maior_produto(lista):
    maior = lista[0] * lista[1] * lista[2]
    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            for k in range(j + 1, len(lista)):
                if lista[i] * lista[j] * lista[k] > maior:
                    maior = lista[i] * lista[j] * lista[k]
    return maior


if __name__ == "__main__":
    # Exemplos de teste
    print(maior_produto([1, 2, 3, 4]))          # 24
    print(maior_produto([-10, -10, 5, 2]))      # 500
    print(maior_produto([7, 1, 3, 9, 2]))       # 189

    # --- ANÁLISE DE COMPLEXIDADE ---
    """
    O algoritmo usa três loops aninhados:
      - Primeiro loop percorre N elementos
      - Segundo loop percorre no máximo N
      - Terceiro loop percorre no máximo N

    Isso gera complexidade O(N^3).

    - Melhor caso: O(N^3), não há saída antecipada.
    - Pior caso: O(N^3), precisa verificar todas as combinações de 3 elementos.

    Espaço extra: O(1), pois só usa variáveis auxiliares.

    Obs.: É possível otimizar.
      - Ordenando a lista (O(N log N)) e comparando:
          1) os 3 maiores números,
          2) os 2 menores (negativos) com o maior número.
      - Assim, a complexidade cai para O(N log N).
    """
