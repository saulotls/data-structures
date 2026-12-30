#Questao 4 - Multilista

import numpy as np

class No:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        self.prox_por_nome = None
        self.prox_por_idade = None
    
class Multilista:
    def __init__(self):
        self.cabeca_por_nome = self.nova_lista()
        self.cabeca_por_idade = self.nova_lista()
    def nova_lista(self):
        return None
    
    def inserir_por_nome(self, no):
        if self.cabeca_por_nome == None:
            self.cabeca_por_nome = no
        else:
            atual = self.cabeca_por_nome
            if no.nome < atual.nome:
                no.prox_por_nome = atual
                self.cabeca_por_nome = no
            elif atual.prox_por_nome != None:
                inseriu = False
                while atual.prox_por_nome != None:
                    if no.nome < atual.prox_por_nome.nome:
                        no.prox_por_nome = atual.prox_por_nome
                        atual.prox_por_nome = no
                        inseriu = True
                        break
                    else:
                        atual = atual.prox_por_nome
                if not inseriu:
                    atual.prox_por_nome = no
            else:
                atual.prox_por_nome = no
    def inserir_por_idade(self, no):
        if self.cabeca_por_idade == None:
            self.cabeca_por_idade = no
        else:
            atual = self.cabeca_por_idade
            if no.idade < atual.idade:
                no.prox_por_idade = atual
                self.cabeca_por_idade = no
            elif atual.prox_por_idade != None:
                inseriu = False
                while atual.prox_por_idade != None:
                    if no.idade < atual.prox_por_idade.idade:
                        no.prox_por_idade = atual.prox_por_idade
                        atual.prox_por_idade = no
                        inseriu = True
                        break
                    else:
                        atual = atual.prox_por_idade
                if not inseriu:
                    atual.prox_por_idade = no
            else:
                atual.prox_por_idade = no
            
    def exibir(self):
        atual_nome = self.cabeca_por_nome
        atual_idade = self.cabeca_por_idade
        while atual_nome != None:
            print(f"{atual_nome.nome} {atual_nome.idade} | {atual_idade.nome} {atual_idade.idade}")
            atual_nome = atual_nome.prox_por_nome
            atual_idade = atual_idade.prox_por_idade
            
            

quantidade = int(input())
lista = Multilista()
for i in np.arange(0, quantidade):
    nome, idade = input().split()
    idade = int(idade)
    no = No(nome, idade)
    lista.inserir_por_nome(no)
    lista.inserir_por_idade(no)
lista.exibir()
