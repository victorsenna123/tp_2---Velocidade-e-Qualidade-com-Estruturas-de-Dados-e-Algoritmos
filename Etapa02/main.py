from typing import List, Dict, Union

Candidato = Dict[str, Union[int, str]]

def selection_sort_por_nome(registros: List[Candidato]) -> List[Candidato]:
    """
    Ordena a lista de registros IN-PLACE pelo campo 'nome'
    em ordem alfabética crescente, usando Selection Sort.
    """
    n = len(registros)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if registros[j]["nome"].casefold() < registros[min_idx]["nome"].casefold():
                min_idx = j
        # troca
        registros[i], registros[min_idx] = registros[min_idx], registros[i]
    return registros


if __name__ == "__main__":
    candidatos = [
        {"ni": 1, "nome": "José", "idade": 28, "pontos": 97},
        {"ni": 2, "nome": "Márcia", "idade": 36, "pontos": 95},
        {"ni": 3, "nome": "André", "idade": 22, "pontos": 90},
        {"ni": 4, "nome": "Bruna", "idade": 38, "pontos": 95},
    ]

    print("Antes:", candidatos)
    selection_sort_por_nome(candidatos)
    print("Depois:", candidatos)
