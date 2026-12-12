class No:
    def __init__(self, valor):
        self.valor = valor
        self.anterior = None

class Pilha:
    def __init__(self):
        self.base = None
        self.topo = None

    def empilhar(self, no):
        if self.base == None:
            self.base = no
            self.topo = no
        else:
            no.anterior = self.topo
            self.topo = no
    
    def opera(self, operacao):
        if operacao == "+":
            self.topo.anterior.valor += self.topo.valor
            self.topo = self.topo.anterior
        elif operacao == "-":
            self.topo.anterior.valor -= self.topo.valor
            self.topo = self.topo.anterior
        elif operacao == "*":
            self.topo.anterior.valor *= self.topo.valor
            self.topo = self.topo.anterior
        elif operacao == "/":
            if self.topo.valor != 0:
                self.topo.anterior.valor //= self.topo.valor
            else:
                self.topo.anterior.valor = 0
            self.topo = self.topo.anterior


pilha = Pilha()
operacoes = ["+", "-", "*", "/"]
for token in input().split():
    if token not in operacoes:
        valor = int(token)
        no = No(valor)
        pilha.empilhar(no)
    else:
        operador = str(token)
        pilha.opera(operador)
print(f'{pilha.base.valor}')
