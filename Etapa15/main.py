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

    def __str__(self):
        return str(list(self.itens))


def simular_filas(eventos):
    caixas = {
        'A': Fila(),
        'B': Fila(),
        'C': Fila(),
        'D': Fila()
    }

    contador_cliente = 1

    for e in eventos:
        if e == ',':
            # imprimir o estado atual das filas
            for chave in ['A', 'B', 'C', 'D']:
                print(f"{chave}: {caixas[chave]}")
            print()  # quebra de linha adicional
        elif e.islower():  # entrada de cliente
            if e == 'a':
                caixas['A'].enqueue(f'C{contador_cliente}')
            elif e == 'b':
                caixas['B'].enqueue(f'C{contador_cliente}')
            elif e == 'c':
                caixas['C'].enqueue(f'C{contador_cliente}')
            elif e == 'd':
                caixas['D'].enqueue(f'C{contador_cliente}')
            contador_cliente += 1
        elif e.isupper():  # saída de cliente
            if e == 'A':
                caixas['A'].dequeue()
            elif e == 'B':
                caixas['B'].dequeue()
            elif e == 'C':
                caixas['C'].dequeue()
            elif e == 'D':
                caixas['D'].dequeue()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python main.py <string_de_eventos>")
        sys.exit(1)

    string_eventos = sys.argv[1]
    simular_filas(string_eventos)
