import sys
from collections import deque

class Fila:
    def __init__(self):
        self.itens = deque()

    def enqueue(self, item):
        self.itens.append(item)

    def dequeue(self):
        if not self.esta_vazia():
            return self.itens.popleft()
        return None

    def esta_vazia(self):
        return len(self.itens) == 0

def simular_fila_unica(caminho_arquivo):
    with open(caminho_arquivo, "r") as f:
        linhas = [linha.strip() for linha in f.readlines() if linha.strip()]

    # Lendo N e M
    N, M = map(int, linhas[0].split())
    # Tempo por item de cada funcionário
    tempo_funcionarios = list(map(int, linhas[1].split()))
    # Quantidade de itens de cada cliente
    itens_clientes = list(map(int, linhas[2].split()))

    # Fila de clientes
    fila = Fila()
    for c in itens_clientes:
        fila.enqueue(c)

    # Lista para controlar quando cada funcionário ficará livre
    tempo_disponivel = [0] * N

    # Processar cada cliente
    while not fila.esta_vazia():
        cliente_itens = fila.dequeue()

        # Escolher funcionário disponível mais cedo
        idx_funcionario = min(range(N), key=lambda i: tempo_disponivel[i])
        # Atualizar tempo em que ele ficará livre
        tempo_disponivel[idx_funcionario] += cliente_itens * tempo_funcionarios[idx_funcionario]

    # O tempo total será o maior valor da lista tempo_disponivel
    print(max(tempo_disponivel))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python main.py <caminho_arquivo>")
        sys.exit(1)

    arquivo = sys.argv[1]
    simular_fila_unica(arquivo)
