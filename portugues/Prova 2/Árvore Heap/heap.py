from fila import *

class No:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None
        self.pai = None

class Heap:
    def __init__(self):
        self.raiz = None

    def inserir(self, novo_no):
        if self.raiz == None:
            self.raiz = novo_no
        else:
            self.inserir_subarvore(self.raiz, novo_no)

    def inserir_subarvore(self, raiz_subarvore, novo_no):
        fila = Fila()
        fila.enfileirar(Elemento(raiz_subarvore))
        procurar = True
        while procurar:
            raiz_temp = (fila.desenfileirar()).valor
            if raiz_temp.esq:
                fila.enfileirar(Elemento(raiz_temp.esq))
                if raiz_temp.dir:
                    fila.enfileirar(Elemento(raiz_temp.dir))
                else: # se direita eh None
                    raiz_temp.dir = novo_no
                    novo_no.pai = raiz_temp
                    self.ajustar_acima(novo_no)
                    procurar = False

            else: # se esquerda eh None
                raiz_temp.esq = novo_no
                novo_no.pai = raiz_temp
                self.ajustar_acima(novo_no)
                procurar = False

    def ajustar_acima(self, no):
        if no.pai:
            if no.valor < no.pai.valor:
                valor_pai = no.pai.valor
                no.pai.valor = no.valor
                no.valor = valor_pai
                self.ajustar_acima(no.pai)

    def imprimir(self):
        fila = Fila()
        fila.enfileirar(Elemento(self.raiz))
        print("Imprimindo Heap...")
        while fila.inicio:
            atual = (fila.desenfileirar()).valor
            print(f"{atual.valor}")
            if atual.esq:
                fila.enfileirar(Elemento(atual.esq))

            if atual.dir:
                fila.enfileirar(Elemento(atual.dir))

def principal():
    heap = Heap()
    heap.inserir(No(9))
    heap.inserir(No(10))
    heap.inserir(No(11))
    heap.inserir(No(12))
    heap.inserir(No(13))
    heap.inserir(No(14))
    heap.inserir(No(15))
    
    heap.imprimir()

    heap.inserir(No(7))

    heap.imprimir()

if __name__ == "__main__":
    principal()
            









