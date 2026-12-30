class No:
    def __init__(self, valor):
        self.valor = valor
        self.esq = None
        self.dir = None
        self.ativo = True

class Arvore:
    def __init__(self):
        self.raiz = self.nova_arvore()

    def nova_arvore(self):
        return None
    
    def limpar_arvore(self):
        self.raiz = None

    def adicionar(self, raiz_subarvore, novo_no):
        if self.raiz == None:
            self.raiz = novo_no
        else:
            if novo_no.valor <= raiz_subarvore.valor: # testa se esquerda
                if raiz_subarvore.esq == None:
                    raiz_subarvore.esq = novo_no
                else:
                    self.adicionar(raiz_subarvore.esq, novo_no)
            else: # testa se direita
                if raiz_subarvore.dir == None:
                    raiz_subarvore.dir = novo_no
                else:
                    self.adicionar(raiz_subarvore.dir, novo_no)

        #def preordem_invertida_removendo(self, raiz_subarvore):  Uma ideia


    def preordem_invertida(self, raiz_subarvore):
        if raiz_subarvore.dir:
            self.preordem_invertida(raiz_subarvore.dir)
        print(raiz_subarvore.valor, end=" ")
        # raiz_subarvore.on = False
        if raiz_subarvore.esq:
            self.preordem_invertida(raiz_subarvore.esq)

arvore = Arvore()
quantidade = int(input())
for item in input().split():
    valor = int(item)
    no = No(valor)
    arvore.adicionar(arvore.raiz, no)
arvore.preordem_invertida(arvore.raiz)
