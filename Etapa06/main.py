def dobra_e_soma(array):
    array_dobrado = []
    for num in array:
        array_dobrado.append(num * 2)

    soma = 0
    for num in array_dobrado:
        soma += num

    return soma


def dobra_e_soma_otimizado(array):
    """
    Versão otimizada:
    Em vez de criar uma nova lista, somamos diretamente o dobro
    de cada número em uma única passagem.
    """
    soma = 0
    for num in array:
        soma += num * 2
    return soma


if __name__ == "__main__":
    exemplo = [1, 2, 3, 4]

    print("Original:", dobra_e_soma(exemplo))          # 20
    print("Otimizado:", dobra_e_soma_otimizado(exemplo))  # 20

    # --- ANÁLISE DE COMPLEXIDADE ---
    """
    Código original:
      - Primeiro loop: percorre o array e cria outro -> O(N)
      - Segundo loop: soma os valores -> O(N)
      - Total: O(N) + O(N) = O(2N), que em notação Big O é O(N).

    Espaço extra: O(N), pois cria uma lista auxiliar "array_dobrado".

    Otimização:
      - Podemos fazer a soma diretamente, sem lista auxiliar.
      - Tempo: O(N) (apenas 1 loop)
      - Espaço: O(1) (não precisa de lista extra)

    Conclusão:
      - Não é possível reduzir a ordem de complexidade (já é O(N)).
      - Mas é possível reduzir a quantidade de passos (de 2 loops para 1 loop)
        e reduzir o uso de memória (de O(N) para O(1)).
    """
