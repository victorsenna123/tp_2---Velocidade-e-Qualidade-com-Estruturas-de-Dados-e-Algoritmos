from typing import List, Union

Number = Union[int, float]

def mediana(lista_ord: List[Number]) -> float:
    """
    Retorna a mediana de uma lista já ordenada.
    Complexidade: O(1) tempo, O(1) espaço.
    """
    n = len(lista_ord)
    if n == 0:
        raise ValueError("lista vazia")
    meio = n // 2
    if n % 2 == 1:
        return float(lista_ord[meio])
    return (lista_ord[meio - 1] + lista_ord[meio]) / 2.0


if __name__ == "__main__":
    exemplos = [
        [1, 2, 3],        # mediana 2
        [1, 2, 3, 4],     # mediana 2.5
        [1.5, 2.5, 3.5],  # mediana 2.5
        [5],              # mediana 5
    ]
    for lst in exemplos:
        print(f"{lst} -> mediana = {mediana(lst)}")
