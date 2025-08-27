from typing import List, Dict, Union

Candidato = Dict[str, Union[int, str]]

def insertion_sort_pontos_idade(registros: List[Candidato]) -> List[Candidato]:
    """
    Ordena a lista de registros IN-PLACE usando Insertion Sort.
    Critérios:
      1. Pontuação (decrescente)
      2. Idade (decrescente, em caso de empate na pontuação)
    """
    for i in range(1, len(registros)):
        chave = registros[i]
        j = i - 1
        # Comparação personalizada
        while j >= 0 and (
            (registros[j]["pontos"] < chave["pontos"]) or
            (registros[j]["pontos"] == chave["pontos"] and registros[j]["idade"] < chave["idade"])
        ):
            registros[j + 1] = registros[j]
            j -= 1
        registros[j + 1] = chave
    return registros


if __name__ == "__main__":
    candidatos = [
        {"ni": 1, "nome": "José", "idade": 28, "pontos": 97},
        {"ni": 2, "nome": "Márcia", "idade": 36, "pontos": 95},
        {"ni": 3, "nome": "André", "idade": 22, "pontos": 95},
        {"ni": 4, "nome": "Bruna", "idade": 38, "pontos": 95},
        {"ni": 5, "nome": "Lucas", "idade": 20, "pontos": 99},
    ]

    print("Antes:", candidatos)
    insertion_sort_pontos_idade(candidatos)
    print("Depois:", candidatos)
