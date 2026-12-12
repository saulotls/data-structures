import numpy as np
import sys

#n = (n-1)+(n-2)
#0, 1, 1, 2, 3, 5, 8, 13, ... 

def fib(posicao):
    if posicao == 0:
        return 0
    elif posicao == 1:
        return 1
    else:
        return fib(posicao-1)+fib(posicao-2)


posicao = int(input())
print(f"Fib({posicao}) = {fib(posicao)}")

'''
if __name__ == '__main__':
    main()

'''
