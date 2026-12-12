import numpy as np

# Questao A - inverte lista
class No:
    def __init__(self, valor):
        self.valor = valor
        self.next = None

class Lista:
    def __init__(self):
        self.head = self.new_list()
        self.tail = No("tail")
        self.head.next = self.tail
    def new_list(self):
        head = No("head")
        return head

    def append(self, no):
        if self.head.next == self.tail:
            no.next = self.tail
            self.head.next = no
        else:
            atual = self.head
            while atual.next != self.tail:
                atual = atual.next
            atual.next = no
            no.next = self.tail
            
    def display(self):
        if self.head.next == self.tail:
            print("Lista vazia")
        else:
            atual = self.head.next
            while atual != self.tail:
                print(atual.valor, end = " ")
                atual = atual.next
    def remove(self, posicao):
        atual = self.head.next
        if posicao == 0:
            self.head.next = atual.next
        else:
            for i in np.arange(0, posicao-1):
                atual = atual.next
            atual.next = atual.next.next
            
    def free_list(self):
        self.head = None
    
    def find_no(self, pos):
        if pos == -1:
            return self.head
        atual = self.head.next
        for i in np.arange(0, pos):
                atual = atual.next
        return atual    
            
    def inverte_sublista(self, inicio, fim): #inicio e fim inclusos
        left = self.find_no(inicio-1)
        right = self.find_no(fim+1) #tá retornando certo?
        no_inicio = self.find_no(inicio)
        no_fim = self.find_no(fim)
        while no_inicio != no_fim:
            no_proximo = no_inicio.next
            no_inicio.next = right
            right = no_inicio
            no_inicio = no_proximo
        no_fim.next = right
        left.next = no_fim

tamanho = int(input())
vetor = np.array(list(map(int, input().split())))
lista = Lista()
for i in vetor:
    novo_no = No(i)
    lista.append(novo_no)

num_inversoes = int(input()) #Numero de inversoes a serem realizadas
for i in np.arange(0, num_inversoes, 1):
    inicio, fim = map(int, input().split()) # 0<=X<N-1 e 1<=Y<=N-1
    lista.inverte_sublista(inicio, fim)
    #l.display()
    
num_remocoes = int(input()) #Numero de remoçoes a serem realizadas R = [1, N-1]
for i in np.arange(0, num_remocoes, 1):
    posicao = int(input()) #posiçao a ser removida
    lista.remove(posicao)
    #l.display()
lista.display()