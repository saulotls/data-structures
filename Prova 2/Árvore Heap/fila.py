class Elemento:
    def __init__(self, valor):
        self.valor = valor
        self.prox = None

class Fila:
    def __init__(self):
        self.inicio = None

    def enfileirar(self, novo_elemento): 
        if self.inicio is None:
            self.inicio = novo_elemento
        else:
            atual = self.inicio
            while atual.prox:
                atual = atual.prox

            atual.prox = novo_elemento

    def desenfileirar(self):
        if self.inicio:
            removido = self.inicio
            self.inicio = removido.prox
            return removido

    def imprimir(self):
        print("Imprimindo fila...")
        if self.inicio:
            atual = self.inicio
            while atual:
                print(f"{atual.valor}")
                atual = atual.prox

fila = Fila()
fila.imprimir()
fila.enfileirar(Elemento(10))
fila.enfileirar(Elemento(100))
fila.enfileirar(Elemento(1000))
fila.enfileirar(Elemento(10000))
fila.imprimir()
fila.desenfileirar()
fila.imprimir()
fila.enfileirar(Elemento(50000))
fila.imprimir()
