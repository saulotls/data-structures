#import gc

class No:
    def __init__(self, valor):
        self.valor = valor
        self.prox = None

    def imprimir(self):
        return(f"Valor: {self.valor}")

class Pilha:
    def __init__(self):
        self.base = None
        self.topo = None

    def empilhar(self, novo_no): #push
        if self.base == None:
            self.base = novo_no
            self.topo = novo_no
        else:
            self.topo.prox = novo_no
            self.topo = novo_no

    def desempilhar(self):
        if self.base != None:
            atual = self.base
            if atual == self.topo:
                self.base = None
                self.topo = None
                del atual
            else:
                while atual.prox != self.topo:
                    atual = atual.prox
                self.topo = atual
                atual = atual.prox
                del atual


    def imprimir(self): #da base para o topo
        if self.base == None:
            print("Pilha vazia")
        else:
            print("Imprimindo pilha...")
            atual = self.base
            while atual != self.topo:
                print(atual.imprimir())
                atual = atual.prox
            print(self.topo.imprimir())

def principal():
    pilha = Pilha()
    pilha.imprimir()
    pilha.empilhar(No(10))
    pilha.imprimir()
    print("---")
    pilha.desempilhar()
    pilha.empilhar(No(100))
    pilha.empilhar(No(1000))
    pilha.empilhar(No(10000))
    pilha.imprimir()
    pilha.desempilhar()
    pilha.imprimir()
    pilha.empilhar(No(50000))
    pilha.imprimir()

if __name__ == "__main__":
    principal()
            









