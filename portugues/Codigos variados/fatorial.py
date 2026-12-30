import numpy as np
import sys

def fat(numero): # recursividade
    if numero == 1: #case base | condição de parada
        return 1

    resultado = numero * fat(numero-1)

    return resultado

def fatorial(numero): # O(n)
    resultado = 1

    for i in np.arange(2, numero+1): #[2, k+1)
        resultado *= i

    return resultado


def principal(): #função principal do nosso código
    numero = int(sys.argv[1])
    print(f"Fatorial de {numero} = {fatorial(numero)}")
    print(f"Fatorial (rec) de {numero} = {fat(numero)}")

if __name__ == '__main__': #chama a função principal
    principal()



