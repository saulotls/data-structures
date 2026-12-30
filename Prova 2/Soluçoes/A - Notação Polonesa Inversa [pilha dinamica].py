class No:
    def __init__(self, valor):
        self.valor = valor
        self.prox = None

class Pilha:
    def __init__(self):
        self.base = None
        self.topo = None

    def empilhar(self, no):
        if self.base == None:
            self.base = no
            self.topo = no
        else:
            self.topo.prox = no
            self.topo = no
    
    def segundo(self):
        penultimo = self.base
        if penultimo.prox:
            while penultimo.prox != self.topo:
                penultimo = penultimo.prox
            return penultimo
        else:
            return self.base
    
    def opera(self, operacao):
        match operacao:
            case "+":
                segundo = self.segundo()
                segundo.valor += self.topo.valor
                self.topo = segundo
                segundo.prox = None
            case "-":
                segundo = self.segundo()
                segundo.valor -= self.topo.valor
                self.topo = segundo
                segundo.prox = None
            case "*":
                segundo = self.segundo()
                segundo.valor *= self.topo.valor
                self.topo = segundo
                segundo.prox = None
            case "/":
                segundo = self.segundo()
                if self.topo.valor != 0:
                    segundo.valor //= self.topo.valor
                else:
                    segundo.valor = 0
                self.topo = segundo
                segundo.prox = None


pilha = Pilha()
operacoes = ["+", "-", "*", "/"]
for token in input().split():
    if token not in operacoes:
        valor = int(token)
        no = No(valor)
        pilha.empilhar(no)
    else:
        pilha.opera(token)
print(f'{pilha.base.valor}')