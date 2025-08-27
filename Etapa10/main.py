def intersecao(arr1, arr2):
    """
    Retorna a interseção de arr1 e arr2 em O(N)
    """
    set1 = set(arr1)
    resultado = [x for x in arr2 if x in set1]
    return resultado


if __name__ == "__main__":
    a = [1, 2, 3, 4, 5]
    b = [0, 2, 4, 6, 8]

    print(f"Interseção: {intersecao(a, b)}")  # [2, 4]

    # Complexidade:
    # - Criar set: O(len(arr1))
    # - Iterar arr2 e checar set: O(len(arr2))
    # => Total: O(N), N = max(len(arr1), len(arr2))
