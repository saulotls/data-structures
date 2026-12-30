# Aula - Python

## Fundamentos Básicos
### -----
### 1. Atribuição e impressão na tela
### -----
a = 51;
print(f"Valor de {a}")
a = 5.1
print(f"Valor de {a}")
a = "teste"
print(f"Valor de {a}")
a = 'teste'
print(f"Valor de {a}")
# outro exemplo de print
b = 10
print(f"Valor de {a} {b}")
print("Valor de", a, b)
### -----
### 2. Operações matemáticas básicas
### -----
b = 17
c = 5
print(f"Valor de {c+b}")
print(f"Valor de {c-b}")
print(f"Valor de {c*b}")
print(f"Valor de {b/c}")
print(f"Valor de {round(b/c, ndigits=2)}")
print(f"Valor de {b/c} {b%c}  {b//c}")
print(f"Valor de {4**(0.5)}")
### -----
### 3. Expressões lógicas
### -----
print(f"Valor de {c == b}")
print(f"Valor de {c > b}")
print(f"Valor de {c >= b}")
print(f"Valor de {c < b}")
print(f"Valor de {c <= b}")
print(f"Valor de {c != b}")
print(f"Valor de {not (c != b)}")

print(f"Valor de {c != b and c < b}")
print(f"Valor de {c != b and c > b}")
print(f"Valor de {c != b or c > b}")
### -----
### 4. if/else
### -----
c = 5
b = 5

if (c > b):
    resultado = c + b
    print(f"Resultado: {resultado}")
elif c == b:
    resultado = c ** b
    print(f"Resultado {resultado}")
else:
    resultado = c - b
    print(f"Resultado: {resultado}")
### -----
### 5. Usando bibliotecas do Python
### -----
# biblioteca básica para operações matemáticas
import math as matematica

print(f"{4**0.5}")
print(f"{matematica.sqrt(4)}")
from math import sqrt as raiz
print(f"{raiz(4)}")
### -----
### 6. Vetores
### -----
### vetores --> numpy
import numpy as np

vetor_zeros = np.zeros(3)
print(vetor_zeros)

vetor_uns = np.ones(3)
print(vetor_uns)

vetor_sequencia = np.arange(5)
print(vetor_sequencia)

vetor_intervalo = np.arange(2,5)
print(vetor_intervalo)

vetor_texto = np.repeat("teste", 10)
print(vetor_texto)
# cria um vetor entre 0 e 1 com '0.1 saltos'

np.arange(0, 1, 0.1)
# cria um vetor entre 0 e 10 com incremento de 2
np.arange(0, 10, 2)
### -----
### 7. Laços
### -----
# estruturas de controle

for valor in vetor_intervalo:
    print(f"Valor: {valor}")
for i in np.arange(len(vetor_intervalo)): 
    print(f"Indice: {i} | Valor: {vetor_intervalo[i]}")
[print(valor) for valor in vetor_sequencia]
i = 0
while i < len(vetor_intervalo):
    print(vetor_intervalo[i])
    i += 1
### -----
### 8. Funções
### -----
# criação de funções
# usando parametros default
def nova_funcao(a, b=1, c=1):
  return (a+b)*c

print(f"{nova_funcao(5)}")
print(f"{nova_funcao(7,10,7)}")
print(f"{nova_funcao(a = 8, c = 9)}")
print(f"{nova_funcao(a = 7, b = 10, c = 7)}")
#print(f"{nova_funcao(segunda_parcela = 10, multiplicador = 7)}")
# como verificar a utilização de funções: help

help(print)
# ou
?print
# como importar funções de um arquivo

from teste import *

print(f"{soma(5,6)}")
print(f"{subtrai(5,6)}")
### -----
### 9. Matrizes
### -----
# criando matrizes
# a função reshape transforma um vetor (1xT) em uma matriz (M, N)
np.arange(12) #1x12
np.arange(12).reshape(4,3) #4x3
matriz_zeros = np.zeros(12).reshape(4,3)
print(matriz_zeros)

matriz_sequencia = np.arange(12).reshape(4,3)
print(matriz_sequencia)
# acessando valores na linha 2 e coluna 2
# lembrem-se que o índice começa do valor 0
matriz_sequencia[2,2]
# recuperando apenas a 1a linha
matriz_sequencia[0, :]
# recuperando apenas os valores da 1a linha e das 2 primeiras colunas
matriz_sequencia[0, 0:2]
# recuperando apenas os valores da 1a coluna
matriz_sequencia[:, 0]
print(matriz_zeros)
print("----")
print(matriz_sequencia)
# concatenando duas matrizes
matriz_concatenada = np.append(matriz_zeros, matriz_sequencia, axis=1)
matriz_concatenada
print(f"m1 = {matriz_zeros.shape}")
print(f"m2 = {matriz_sequencia.shape}")
print(f"m3 = {matriz_concatenada.shape}")
### -----
### 13. Salvando em arquivos 
### -----
#salvando em arquivo
np.savetxt("teste.csv", matriz_concatenada, delimiter=",")
#lendo de um arquivo
np.genfromtxt("teste.csv", delimiter=',')

#23/08/2023
#Aula no LAB
#Noções básicas de POO para se ter idéia de como trabalharemos com Estrutura de dados
#Atributos e métodos(funções)

#--Instancia é trazer do abstrato para o concreto--
class robo:
    def __init__(self):
        self.identificador = ""
        self.amigo = None
    def define_id(self, identificador):
        self.identificador = identificador
    def mostra_id(self):
        return self.identificador
    def define_amigo(self, amigo):
        self.amigo = amigo
    def mostra_amigo():
        return self.amigo.mostra_id()
saulo = robo()
paulo = robo()
saulo.define_id("Saulo")
paulo.define_id("Paulo")
saulo.
