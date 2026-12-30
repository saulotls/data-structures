class Elemento:
    def __init__(self, identificador, tempo):
        self.identificador = identificador
        self.tempo = tempo
        self.prox = None
    
class Fila:
    def __init__(self, tempo_maximo, tempo_salvar):
        self.inicio = None
        self.fim = None
        self.tempo_total = 0
        self.tempo_maximo = tempo_maximo
        self.tempo_salvar = tempo_salvar
        self.letra = chr(ord("A") - 1)
    def ler(self):
        for tempo in input().split():
            self.letra = chr(ord(self.letra) + 1)
            identificador = self.letra
            elemento = Elemento(identificador, int(tempo))
            if self.inicio == None:
                self.inicio = elemento
            elif self.inicio.prox == None:
                self.inicio.prox = elemento
                self.fim = elemento
            else:
                self.fim.prox = elemento
                self.fim = elemento

    def atualizar(self):
        if self.inicio.tempo >= self.tempo_maximo: # (tempo limite de execuçao do programa)
            self.tempo_total += self.tempo_maximo
            self.inicio.tempo -= self.tempo_maximo
            #tira self.inicio da fila
            if self.inicio.tempo <= 0:
                self.imprimir_saida()	
                if self.inicio.prox:
                    self.inicio = self.inicio.prox
                    #self.atualizar()
                else:
                    self.inicio = None
                    self.fim = None
            #joga pro final da fila (ainda tem tempo)
            else:
                self.tempo_total += self.tempo_salvar
                if self.inicio.prox:
                    self.fim.prox = self.inicio
                    self.fim = self.inicio
                    proximo = self.inicio.prox
                    self.inicio.prox = None
                    self.inicio = proximo
                    #self.atualizar()
        else: #tempo do processo < tempo_maximo (tempo limite de execuçao do programa)
            self.tempo_total += self.inicio.tempo
            self.imprimir_saida()
            if self.inicio.prox:
                self.inicio = self.inicio.prox
                #self.atualizar()
            else:
                self.inicio = None
                self.fim = None
    def imprimir_saida(self):
        print(f'{self.inicio.identificador} {self.tempo_total}')

tempo_maximo, tempo_salvar = map(int, input().split())
fila = Fila(tempo_maximo, tempo_salvar)
fila.ler()
while fila.cabeca:
    fila.atualizar()