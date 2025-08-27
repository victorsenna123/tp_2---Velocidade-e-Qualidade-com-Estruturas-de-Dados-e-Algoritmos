class Pilha:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def esta_vazia(self):
        return len(self.items) == 0


def inverter_string(s):
    p = Pilha()
    for c in s:
        p.push(c)

    resultado = ""
    while not p.esta_vazia():
        resultado += p.pop()

    return resultado


if __name__ == "__main__":
    texto = "abcde"
    print(f"Original: {texto} -> Invertido: {inverter_string(texto)}")  # "edcba"

    # Complexidade:
    # - Inserir todos os caracteres: O(N)
    # - Remover todos da pilha: O(N)
    # => Total: O(N)
