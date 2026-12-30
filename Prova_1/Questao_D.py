#Questao 4 - Multilista

import numpy as np

class No:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        self.next_por_nome = None
        self.next_por_idade = None
    
class Multilista:
    def __init__(self):
        self.head_por_nome = self.new_list()
        self.head_por_idade = self.new_list()
    def new_list(self):
        return None
    
    def insert_n(self, no):
        if self.head_por_nome == None:
            self.head_por_nome = no
        else:
            atual = self.head_por_nome
            if no.nome < atual.nome:
                no.next_por_nome = atual
                self.head_por_nome = no
            elif atual.next_por_nome != None:
                inseriu = False
                while atual.next_por_nome != None:
                    if no.nome < atual.next_por_nome.nome:
                        no.next_por_nome = atual.next_por_nome
                        atual.next_por_nome = no
                        inseriu = True
                        break
                    else:
                        atual = atual.next_por_nome
                if not inseriu:
                    atual.next_por_nome = no
            else:
                atual.next_por_nome = no
    def insert_i(self, no):
        if self.head_por_idade == None:
            self.head_por_idade = no
        else:
            atual = self.head_por_idade
            if no.idade < atual.idade:
                no.next_por_idade = atual
                self.head_por_idade = no
            elif atual.next_por_idade != None:
                inseriu = False
                while atual.next_por_idade != None:
                    if no.idade < atual.next_por_idade.idade:
                        no.next_por_idade = atual.next_por_idade
                        atual.next_por_idade = no
                        inseriu = True
                        break
                    else:
                        atual = atual.next_por_idade
                if not inseriu:
                    atual.next_por_idade = no
            else:
                atual.next_por_idade = no
            
    def display(self):
        atual_nome = self.head_por_nome
        atual_idade = self.head_por_idade
        while atual_nome != None:
            print(f"{atual_nome.nome} {atual_nome.idade} | {atual_idade.nome} {atual_idade.idade}")
            atual_nome = atual_nome.next_por_nome
            atual_idade = atual_idade.next_por_idade
            
            

quantidade = int(input())
lista = Multilista()
for i in np.arange(0, quantidade):
    nome, idade = input().split()
    idade = int(idade)
    no = No(nome, idade)
    lista.insert_n(no)
    lista.insert_i(no)
lista.display()
