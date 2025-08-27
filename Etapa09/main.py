def soma_10(array):
    """
    Versão otimizada usando um set para armazenar complementos.
    Complexidade: O(N)
    """
    vistos = set()
    for num in array:
        if 10 - num in vistos:
            return True
        vistos.add(num)
    return False


if __name__ == "__main__":
    exemplos = [
        [1, 2, 3, 7],
        [5, 5],
        [0, 1, 2, 3]
    ]

    for arr in exemplos:
        print(f"{arr} -> soma_10? {soma_10(arr)}")

    # --- ANÁLISE DE COMPLEXIDADE ---
    """
    Cada elemento é processado uma vez.
    - Acesso e inserção em set: O(1)
    - Loop: N elementos
    => Complexidade: O(N)
    """
