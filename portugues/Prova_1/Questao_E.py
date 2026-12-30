# Máquina de Turing

# import numpy as np

class Celula:
    def __init__(self, valor):
        self.valor = valor
        self.prox = None
        self.ant = None
class Lista:
    def __init__(self):
        self.cabeca = None
        self.atual = None
    def move_esq(self):
        if lista.atual.ant == None:
            nova_celula = Celula("b")
            nova_celula.prox = lista.atual
            lista.atual.ant = nova_celula
            lista.cabeca = nova_celula
            lista.atual = nova_celula
        else:
            lista.atual = lista.atual.ant
    def move_dir(self):
        if lista.atual.prox == None:
            nova_celula = Celula("b")
            nova_celula.ant = lista.atual
            lista.atual.prox = nova_celula
            lista.atual = nova_celula
        else:
            lista.atual = lista.atual.prox
    def transicao(self, simbolo, direcao):
        if simbolo != "b":
            lista.atual.valor = simbolo
            if direcao == "E":
                self.move_esq()
            else:
                self.move_dir()
        else:
            if lista.atual.ant == None or lista.atual.prox == None:
                lista.atual.valor = simbolo
                if direcao == "E":
                    self.move_esq()
                else:
                    self.move_dir()
            elif lista.atual.ant.valor == "b" or lista.atual.prox.valor == "b":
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
    def exibir(self):
        ponteiro = self.cabeca
        while ponteiro != None:
            if ponteiro.valor != "b":
                print(ponteiro.valor, end="")
            ponteiro = ponteiro.prox
lista = Lista()
for caractere in input():
    nova_celula = Celula(caractere)
    if lista.cabeca == None:
        lista.cabeca = nova_celula
    else:
        ponteiro = lista.cabeca
        while ponteiro.prox != None:
            ponteiro = ponteiro.prox
        ponteiro.prox = nova_celula
        nova_celula.ant = ponteiro
lista.atual = lista.cabeca
quantidade_transicoes = int(input())
for i in range(0, quantidade_transicoes):
    simbolo, direcao = input().split()
    lista.transicao(simbolo,direcao)
lista.exibir()