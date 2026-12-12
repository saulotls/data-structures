import numpy as np

# Questao B - Mensagens Criptografadas
class Letra: 
    def __init__(self, cifrada, romana):
        self.cifrada = cifrada
        self.romana = romana
        self.prev = None
        self.next = None
        
class Alfabet:
    def __init__(self):
        self.head = self.new_list()
        
    def new_list(self):
        return None

    def append(self, letra):
        if self.head == None:
            self.head = letra
            letra.next = letra
            letra.prev = letra
        else:
            if self.head.next == self.head:
                self.head.next = letra
                self.head.prev = letra
                letra.prev = self.head
                letra.next = self.head
            else:
                atual = self.head
                while atual.next != self.head:
                    atual = atual.next
                atual.next = letra
                self.head.prev = letra
                letra.next = self.head
                letra.prev = atual
            
    def free_list(self):
        self.head = None
        
    def decifra(self, pal_cifra, chave):
        letra = self.head
        decifrada = ""
        for caractere in pal_cifra:
            while letra.cifrada != caractere:
                letra = letra.next
            for j in np.arange(0, chave):
                letra = letra.prev
            decifrada += letra.romana
        return decifrada
        
    def cifra(self, pal_roman, chave):
        letra = self.head
        cifrada = ""
        for caractere in pal_roman:
            while letra.romana != caractere:
                letra = letra.next
            for j in np.arange(0, chave):
                letra = letra.next
            cifrada += letra.cifrada
        return cifrada
        

alfabeto = Alfabet()
for i in np.arange(0, 26):
    simbolo_cifrado, letra_romana = input().split()
    letra = Letra(simbolo_cifrado, letra_romana)
    alfabeto.append(letra)

chave = int(input())
pal_cifrada = input()
print(alfabeto.decifra(pal_cifrada, chave))
pal_romana = input()
print(alfabeto.cifra(pal_romana, chave))
