class No:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None

class Arvore:
    def __init__(self):
        self.raiz = None

    def inserir(self, novo_no):
        if self.raiz == None:
            self.raiz = novo_no
        else:
            self.inserir_subarvore(self.raiz, novo_no)

    def inserir_subarvore(self, raiz_subarvore, novo_no):
        if novo_no.valor <= raiz_subarvore.valor: # testa se esquerda
            if raiz_subarvore.esq == None:
                raiz_subarvore.esq = novo_no
            else:
                self.inserir_subarvore(raiz_subarvore.esq, novo_no)
        else: # testa se direita
            if raiz_subarvore.dir == None:
                raiz_subarvore.dir = novo_no
            else:
                self.inserir_subarvore(raiz_subarvore.dir, novo_no)

    def preordem(self, raiz_subarvore):
        if raiz_subarvore:
            print(f'{raiz_subarvore.valor}')
            self.preordem(raiz_subarvore.esq)
            self.preordem(raiz_subarvore.dir)

def principal():
    arvore = Arvore()
    arvore.inserir(No(50))
    arvore.inserir(No(10))
    arvore.inserir(No(60))
    arvore.inserir(No(5))
    arvore.inserir(No(30))
    arvore.inserir(No(55))
    arvore.inserir(No(70))
    arvore.inserir(No(4))
    arvore.inserir(No(7))
    arvore.preordem(arvore.raiz)

if __name__ == "__main__":
    principal()
            









