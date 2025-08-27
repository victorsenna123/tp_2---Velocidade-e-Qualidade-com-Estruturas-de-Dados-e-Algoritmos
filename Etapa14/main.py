import sys

class Pilha:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.esta_vazia():
            return self.items.pop()
        raise IndexError("Pilha vazia")

    def esta_vazia(self):
        return len(self.items) == 0

def executar_arquivo(caminho_arquivo):
    pilha = Pilha()
    RAM = [0] * 64  # memória simulada

    with open(caminho_arquivo, "r") as f:
        linhas = [linha.strip() for linha in f.readlines() if linha.strip()]

    for linha in linhas:
        partes = linha.split()
        comando = partes[0]

        if comando == "push":
            valor = partes[1]
            if valor.startswith("R"):  # push R<n>
                pos = int(valor[1:])
                pilha.push(RAM[pos])
            else:  # push <constante>
                pilha.push(int(valor))

        elif comando == "pop":
            pos = int(partes[1][1:])  # pop R<n>
            RAM[pos] = pilha.pop()

        elif comando == "add":
            b = pilha.pop()
            a = pilha.pop()
            pilha.push(a + b)

        elif comando == "mul":
            b = pilha.pop()
            a = pilha.pop()
            pilha.push(a * b)

        elif comando == "div":
            b = pilha.pop()
            a = pilha.pop()
            pilha.push(a // b)  # divisão inteira

        elif comando == "sub":
            b = pilha.pop()
            a = pilha.pop()
            pilha.push(a - b)

        elif comando == "print":
            print(pilha.pop())

        else:
            raise ValueError(f"Comando desconhecido: {comando}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python main.py <caminho_arquivo>")
        sys.exit(1)

    arquivo = sys.argv[1]
    executar_arquivo(arquivo)
