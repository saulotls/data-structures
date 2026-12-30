import numpy as np

# Questao A - inverte lista
class No:
    def __init__(self, valor):
        self.valor = valor
        self.prox = None

class Lista:
    def __init__(self):
        self.cabeca = self.nova_lista()
        self.cauda = No("cauda")
        self.cabeca.prox = self.cauda
    def nova_lista(self):
        cabeca = No("cabeca")
        return cabeca

    def anexar(self, no):
        if self.cabeca.prox == self.cauda:
            no.prox = self.cauda
            self.cabeca.prox = no
        else:
            atual = self.cabeca
            while atual.prox != self.cauda:
                atual = atual.prox
            atual.prox = no
            no.prox = self.cauda
            
    def exibir(self):
        if self.cabeca.prox == self.cauda:
            print("Lista vazia")
        else:
            atual = self.cabeca.prox
            while atual != self.cauda:
                print(atual.valor, end = " ")
                atual = atual.prox
    def remover(self, posicao):
        atual = self.cabeca.prox
        if posicao == 0:
            self.cabeca.prox = atual.prox
        else:
            for i in np.arange(0, posicao-1):
                atual = atual.prox
            atual.prox = atual.prox.prox
            
    def liberar_lista(self):
        self.cabeca = None
    
    def buscar_no(self, pos):
        if pos == -1:
            return self.cabeca
        atual = self.cabeca.prox
        for i in np.arange(0, pos):
                atual = atual.prox
        return atual    
            
    def inverte_sublista(self, inicio, fim): #inicio e fim inclusos
        esquerda = self.buscar_no(inicio-1)
        direita = self.buscar_no(fim+1) #tá retornando certo?
        no_inicio = self.buscar_no(inicio)
        no_fim = self.buscar_no(fim)
        while no_inicio != no_fim:
            no_proximo = no_inicio.prox
            no_inicio.prox = direita
            direita = no_inicio
            no_inicio = no_proximo
        no_fim.prox = direita
        esquerda.prox = no_fim

tamanho = int(input())
vetor = np.array(list(map(int, input().split())))
lista = Lista()
for i in vetor:
    novo_no = No(i)
    lista.anexar(novo_no)

num_inversoes = int(input()) #Numero de inversoes a serem realizadas
for i in np.arange(0, num_inversoes, 1):
    inicio, fim = map(int, input().split()) # 0<=X<N-1 e 1<=Y<=N-1
    lista.inverte_sublista(inicio, fim)
    #l.display()
    
num_remocoes = int(input()) #Numero de remoçoes a serem realizadas R = [1, N-1]
for i in np.arange(0, num_remocoes, 1):
    posicao = int(input()) #posiçao a ser removida
    lista.remover(posicao)
    #l.display()
lista.exibir()