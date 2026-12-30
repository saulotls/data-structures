import numpy as np
import sys

def soma (limite):
    resultado = 1

    for i in np.arange(2, limite+1): #[2, limite+1)
        resultado += i

    return resultado

def soma2(limite):
    resultado = (limite*(limite+1))/2
    return int(resultado)

def principal():  #função principal
    limite = int(sys.argv[1])
    resultado = soma(limite)
    print(f"Resultado de k={limite}: {resultado}")

    resultado = soma2(limite)
    print(f"Resultado-2 de k={limite}: {resultado}")

if __name__ == '__main__': #chama a função principal
    principal()







