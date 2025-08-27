from collections import Counter

def primeiro_nao_duplicado(s):
    contador = Counter(s)
    for c in s:
        if contador[c] == 1:
            return c
    return None


if __name__ == "__main__":
    texto = "minimamente"
    print(f"Primeiro não duplicado: {primeiro_nao_duplicado(texto)}")  # 'a'

    # Complexidade:
    # - Contagem de caracteres: O(N)
    # - Iteração para achar primeiro não duplicado: O(N)
    # => Total: O(N)
