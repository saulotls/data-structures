# Máquina de Turing

# import numpy as np

class Celula:
    def __init__(self, valor):
        self.valor = valor
        self.next = None
        self.prev = None
class Lista:
    def __init__(self):
        self.head = None
        self.atual = None
    def move_esq(self):
        if lista.atual.prev == None:
            nova_celula = Celula("b")
            nova_celula.next = lista.atual
            lista.atual.prev = nova_celula
            lista.head = nova_celula
            lista.atual = nova_celula
        else:
            lista.atual = lista.atual.prev
    def move_dir(self):
        if lista.atual.next == None:
            nova_celula = Celula("b")
            nova_celula.prev = lista.atual
            lista.atual.next = nova_celula
            lista.atual = nova_celula
        else:
            lista.atual = lista.atual.next
    def transicao(self, simbolo, direcao):
        if simbolo != "b":
            lista.atual.valor = simbolo
            if direcao == "E":
                self.move_esq()
            else:
                self.move_dir()
        else:
            if lista.atual.prev == None or lista.atual.next == None:
                lista.atual.valor = simbolo
                if direcao == "E":
                    self.move_esq()
                else:
                    self.move_dir()
            elif lista.atual.prev.valor == "b" or lista.atual.next.valor == "b":
                lista.atual.valor = simbolo
                if direcao == "E":
                    self.move_esq()
                else:
                    self.move_dir()
            else:
                if direcao == "E":
                    self.move_esq()
                else:
                    self.move_dir()
    def display(self):
        ponteiro = self.head
        while ponteiro != None:
            if ponteiro.valor != "b":
                print(ponteiro.valor, end="")
            ponteiro = ponteiro.next
lista = Lista()
for caractere in input():
    nova_celula = Celula(caractere)
    if lista.head == None:
        lista.head = nova_celula
    else:
        ponteiro = lista.head
        while ponteiro.next != None:
            ponteiro = ponteiro.next
        ponteiro.next = nova_celula
        nova_celula.prev = ponteiro
lista.atual = lista.head
quantidade_transicoes = int(input())
for i in range(0, quantidade_transicoes):
    simbolo, direcao = input().split()
    lista.transicao(simbolo,direcao)
lista.display()