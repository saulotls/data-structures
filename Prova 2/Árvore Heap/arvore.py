class No:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None

class Arvore:
    def __init__(self):
        self.raiz = None

    def inserir(self, raiz_subarvore, novo_no):
        if self.raiz == None:
            self.raiz = novo_no
        else:
            if novo_no.valor <= raiz_subarvore.valor: # testa se esquerda
                if raiz_subarvore.esq == None:
                    raiz_subarvore.esq = novo_no
                else:
                    self.inserir(raiz_subarvore.esq, novo_no)
            else: # testa se direita
                if raiz_subarvore.dir == None:
                    raiz_subarvore.dir = novo_no
                else:
                    self.inserir(raiz_subarvore.dir, novo_no)

    def preordem(self, raiz_subarvore):
        if raiz_subarvore:
            print(f'{raiz_subarvore.valor}')
            self.preordem(raiz_subarvore.esq)
            self.preordem(raiz_subarvore.dir)

arvore = Arvore()
arvore.inserir(arvore.raiz, No(50))
arvore.inserir(arvore.raiz, No(10))
arvore.inserir(arvore.raiz, No(60))
arvore.inserir(arvore.raiz, No(5))
arvore.inserir(arvore.raiz, No(30))
arvore.inserir(arvore.raiz, No(55))
arvore.inserir(arvore.raiz, No(70))
arvore.inserir(arvore.raiz, No(4))
arvore.inserir(arvore.raiz, No(7))
arvore.preordem(arvore.raiz)
            









