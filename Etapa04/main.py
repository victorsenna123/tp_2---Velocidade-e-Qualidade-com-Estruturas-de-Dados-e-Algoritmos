def soma_100(lista):
    esq = 0
    dir = len(lista) - 1
    while esq < len(lista) // 2:
        if lista[esq] + lista[dir] != 100:
            return False
        esq += 1
        dir -= 1
    return True


if __name__ == "__main__":
    # Exemplos de teste
    print(soma_100([10, 20, 80, 90]))   # True (10+90=100, 20+80=100)
    print(soma_100([50, 50, 60, 40]))   # True
    print(soma_100([10, 20, 30, 40]))   # False

    # --- ANÁLISE DE COMPLEXIDADE ---
    """
    A função percorre no máximo N/2 pares da lista (1º+último, 2º+penúltimo...).
    Portanto, a complexidade é O(N), pois o tempo cresce linearmente com o tamanho da lista.

    - Melhor caso: O(1), se o primeiro par já falhar (retorno imediato).
    - Pior caso: O(N), quando precisa verificar todos os pares.

    Espaço extra: O(1), pois só usa variáveis auxiliares.
    """
