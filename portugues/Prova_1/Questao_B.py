import numpy as np

# Questao B - Mensagens Criptografadas
class Letra: 
    def __init__(self, cifrada, romana):
        self.cifrada = cifrada
        self.romana = romana
        self.ant = None
        self.prox = None
        
class Alfabeto:
    def __init__(self):
        self.cabeca = self.nova_lista()
        
    def nova_lista(self):
        return None

    def anexar(self, letra):
        if self.cabeca == None:
            self.cabeca = letra
            letra.prox = letra
            letra.ant = letra
        else:
            if self.cabeca.prox == self.cabeca:
                self.cabeca.prox = letra
                self.cabeca.ant = letra
                letra.ant = self.cabeca
                letra.prox = self.cabeca
            else:
                atual = self.cabeca
                while atual.prox != self.cabeca:
                    atual = atual.prox
                atual.prox = letra
                self.cabeca.ant = letra
                letra.prox = self.cabeca
                letra.ant = atual
            
    def liberar_lista(self):
        self.cabeca = None
        
    def decifra(self, pal_cifra, chave):
        letra = self.cabeca
        decifrada = ""
        for caractere in pal_cifra:
            while letra.cifrada != caractere:
                letra = letra.prox
            for j in np.arange(0, chave):
                letra = letra.ant
            decifrada += letra.romana
        return decifrada
        
    def cifra(self, pal_romana, chave):
        letra = self.cabeca
        cifrada = ""
        for caractere in pal_romana:
            while letra.romana != caractere:
                letra = letra.prox
            for j in np.arange(0, chave):
                letra = letra.prox
            cifrada += letra.cifrada
        return cifrada
        

alfabeto = Alfabeto()
for i in np.arange(0, 26):
    simbolo_cifrado, letra_romana = input().split()
    letra = Letra(simbolo_cifrado, letra_romana)
    alfabeto.anexar(letra)

chave = int(input())
pal_cifrada = input()
print(alfabeto.decifra(pal_cifrada, chave))
pal_romana = input()
print(alfabeto.cifra(pal_romana, chave))
