import numpy as np
import sys

class Lista:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.tamanho = 0
        self.elementos = np.zeros(self.capacidade)

    def esta_vazia(self):
        if self.tamanho == 0:
            print(f"Lista Vazia")
            return True
        else:
            print(f"Há elementos")
            return False

    def imprimir(self):
        for i in np.arange(self.tamanho):
            print(self.elementos[i])

    def inserir(self, elemento):
        if self.tamanho == self.capacidade:
            print("Erro, lista cheia")
        else:
            self.elementos[self.tamanho] = elemento
            self.tamanho += 1

    def limpar(self):
        self.tamanho = 0

def principal():
    capacidade = int(sys.argv[1])
    lista = Lista(capacidade)
    lista.esta_vazia()
    lista.inserir(5)
    lista.inserir(10)
    lista.inserir(15)
    lista.inserir(20)
    lista.esta_vazia()
    lista.imprimir()
    lista.limpar()
    lista.esta_vazia()
    lista.imprimir()

if __name__ == "__main__":
    principal()



