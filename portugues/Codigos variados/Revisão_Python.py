#!/usr/bin/env python
# coding: utf-8

# # Aula - Python
# 
# ## Fundamentos Básicos

# ### -----
# ### 1. Atribuição e impressão na tela
# ### -----

# In[1]:


valor_exemplo = 51;
print(f"Valor de {valor_exemplo}")
valor_exemplo = 5.1
print(f"Valor de {valor_exemplo}")
valor_exemplo = "teste"
print(f"Valor de {valor_exemplo}")
valor_exemplo = 'teste'
print(f"Valor de {valor_exemplo}")


# In[2]:


# outro exemplo de print
primeiro_numero = 10
print(f"Valor de {valor_exemplo} {primeiro_numero}")
print("Valor de", valor_exemplo, primeiro_numero)


# ### -----
# ### 2. Operações matemáticas básicas
# ### -----

# In[3]:


primeiro_numero = 17
segundo_numero = 5
print(f"Valor de {segundo_numero+primeiro_numero}")
print(f"Valor de {segundo_numero-primeiro_numero}")
print(f"Valor de {segundo_numero*primeiro_numero}")
print(f"Valor de {primeiro_numero/segundo_numero}")
print(f"Valor de {round(primeiro_numero/segundo_numero, ndigits=2)}")
print(f"Valor de {primeiro_numero/segundo_numero} {primeiro_numero%segundo_numero}  {primeiro_numero//segundo_numero}")
print(f"Valor de {4**(0.5)}")


# ### -----
# ### 3. Expressões lógicas
# ### -----

# In[4]:


print(f"Valor de {segundo_numero == primeiro_numero}")
print(f"Valor de {segundo_numero > primeiro_numero}")
print(f"Valor de {segundo_numero >= primeiro_numero}")
print(f"Valor de {segundo_numero < primeiro_numero}")
print(f"Valor de {segundo_numero <= primeiro_numero}")
print(f"Valor de {segundo_numero != primeiro_numero}")
print(f"Valor de {not (segundo_numero != primeiro_numero)}")

print(f"Valor de {segundo_numero != primeiro_numero and segundo_numero < primeiro_numero}")
print(f"Valor de {segundo_numero != primeiro_numero and segundo_numero > primeiro_numero}")
print(f"Valor de {segundo_numero != primeiro_numero or segundo_numero > primeiro_numero}")


# ### -----
# ### 4. if/else
# ### -----

# In[6]:


segundo_numero = 5
primeiro_numero = 5

if (segundo_numero > primeiro_numero):
    resultado = segundo_numero + primeiro_numero
    print(f"Resultado: {resultado}")
elif segundo_numero == primeiro_numero:
    resultado = segundo_numero ** primeiro_numero
    print(f"Resultado {resultado}")
else:
    resultado = segundo_numero - primeiro_numero
    print(f"Resultado: {resultado}")


# ### -----
# ### 5. Usando bibliotecas do Python
# ### -----

# In[9]:


# biblioteca básica para operações matemáticas
import math as matematica

print(f"{4**0.5}")
print(f"{matematica.sqrt(4)}")


# In[11]:


from math import sqrt as raiz
print(f"{raiz(4)}")


# ### -----
# ### 6. Vetores
# ### -----

# In[1]:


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


# In[21]:


# cria um vetor entre 0 e 1 com '0.1 saltos'

np.arange(0, 1, 0.1)


# In[10]:


# cria um vetor entre 0 e 10 com incremento de 2
np.arange(0, 10, 2)


# In[4]:


# gerando vetores aleatórios
np.random.randint(1,50,3)


# In[5]:


np.array([1,2,3,4])


# ### -----
# ### 7. Laços
# ### -----

# In[26]:


# estruturas de controle

for valor in vetor_intervalo:
    print(f"Valor: {valor}")


# In[28]:


for i in np.arange(len(vetor_intervalo)): 
    print(f"Indice: {i} | Valor: {vetor_intervalo[i]}")


# In[12]:


[print(valor) for valor in vetor_sequencia]


# In[30]:


i = 0
while i < len(vetor_intervalo):
    print(vetor_intervalo[i])
    i += 1


# ### -----
# ### 8. Funções
# ### -----

# In[36]:


# criação de funções
# usando parametros default
def nova_funcao(primeira_parcela, segunda_parcela=1, multiplicador=1):
  return (primeira_parcela+segunda_parcela)*multiplicador


# In[37]:


print(f"{nova_funcao(5)}")
print(f"{nova_funcao(7,10,7)}")
print(f"{nova_funcao(primeira_parcela = 8, multiplicador = 9)}")
print(f"{nova_funcao(primeira_parcela = 7, segunda_parcela = 10, multiplicador = 7)}")
#print(f"{nova_funcao(segunda_parcela = 10, multiplicador = 7)}")


# In[19]:


# como verificar a utilização de funções: help

help(print)
# ou
get_ipython().run_line_magic('pinfo', 'print')


# In[40]:


# como importar funções de um arquivo

from teste import *

print(f"{soma(5,6)}")
print(f"{subtrai(5,6)}")


# ### -----
# ### 9. Matrizes
# ### -----

# In[27]:


# criando matrizes
# a função reshape transforma um vetor (1xT) em uma matriz (M, N)
np.arange(12) #1x12


# In[8]:


np.arange(12).reshape(4,3) #4x3


# In[11]:


np.arange(12).reshape(4,3).astype(float) #4x3


# In[47]:


matriz_zeros = np.zeros(12).reshape(4,3)
print(matriz_zeros)

matriz_sequencia = np.arange(12).reshape(4,3)
print(matriz_sequencia)


# In[30]:


# acessando valores na linha 2 e coluna 2
# lembrem-se que o índice começa do valor 0
matriz_sequencia[2,2]


# In[48]:


# recuperando apenas a 1a linha
matriz_sequencia[0, :]


# In[32]:


# recuperando apenas os valores da 1a linha e das 2 primeiras colunas
matriz_sequencia[0, 0:2]


# In[33]:


# recuperando apenas os valores da 1a coluna
matriz_sequencia[:, 0]


# In[51]:


print(matriz_zeros)
print("----")
print(matriz_sequencia)


# In[53]:


# concatenando duas matrizes
matriz_concatenada = np.append(matriz_zeros, matriz_sequencia, axis=1)
matriz_concatenada


# In[43]:


print(f"m1 = {matriz_zeros.shape}")
print(f"m2 = {matriz_sequencia.shape}")
print(f"m3 = {matriz_concatenada.shape}")


# ### -----
# ### 13. Salvando em arquivos 
# ### -----

# In[54]:


#salvando em arquivo
np.savetxt("teste.csv", matriz_concatenada, delimiter=",")


# In[55]:


#lendo de um arquivo
np.genfromtxt("teste.csv", delimiter=',')


# In[ ]:




