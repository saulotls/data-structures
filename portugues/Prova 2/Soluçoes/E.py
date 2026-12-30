
class No:
    def __init__(self, identificador, prioridade):
        self.identificador = identificador
        self.prioridade = prioridade
        self.esq = None
        self.dir = None
        self.pai = None

class Elemento: #vai ser um nó
    def __init__(self, no):
        self.no = no
        self.prox = None

class Fila:
    def __init__(self):
        self.inicio = None

    #pega elementos(nos) da arvore de cima pra baixo, esquerda pra direta
    #vai enfileirando e verificando se tem filhos até encontrar local vazio
    def enfileirar(self, elemento): 
        if self.inicio is None:
            self.inicio = elemento
        else:
            atual = self.inicio
            while atual.prox:
                atual = atual.prox
            atual.prox = elemento
    #se nao tem local vazio, tira no da fila (FIFO)
    def desenfileirar(self): #remove o primeiro da filha
        if self.inicio:
            removido = self.inicio
            self.inicio = removido.prox
            return removido

class Heap:
    def __init__(self):
        self.raiz = None

    def inserir(self, no):
        if self.raiz == None:
            self.raiz = no
        else:
            self.inserir_subarvore(self.raiz, no)
    #usando fila, busca um local vazio para inserir
    #depois já dá o fix up para cumprir a propriedade da mini-heap
    def inserir_subarvore(self, raiz_subarvore, no):
        fila = Fila()
        fila.enfileirar(Elemento(raiz_subarvore))
        procurar = True
        while procurar:
            raiz_temp = (fila.desenfileirar()).no #elemento.no
            if raiz_temp.esq:
                fila.enfileirar(Elemento(raiz_temp.esq))
                if raiz_temp.dir:
                    fila.enfileirar(Elemento(raiz_temp.dir))
                else: # se direita eh None
                    raiz_temp.dir = no
                    no.pai = raiz_temp
                    self.ajustar_acima(no)
                    procurar = False
            else: # se esquerda eh None
                raiz_temp.esq = no
                no.pai = raiz_temp
                self.ajustar_acima(no)
                procurar = False
    #ajeita arvore obrigando nós pai a terem prioridade mais alta (pai.prioridade < filhos.prioridade)
    def ajustar_acima(self, no):
        if no.pai:
            if no.prioridade < no.pai.prioridade:
                copia_pai = No(no.pai.identificador, no.pai.prioridade)
                no.pai.prioridade = no.prioridade
                no.pai.identificador = no.identificador
                no.prioridade = copia_pai.prioridade
                no.identificador = copia_pai.identificador
                self.ajustar_acima(no.pai)

    #implementar remoçao de nó --que já foi processado--
    def buscar_ultimo(self):
        raiz = self.raiz
        fila = Fila()
        fila.enfileirar(Elemento(raiz))
        procurar = True
        while procurar:
            raiz_temp = (fila.desenfileirar()).no #elemento.no
            if raiz_temp.esq:
                fila.enfileirar(Elemento(raiz_temp.esq))
                if raiz_temp.dir:
                    fila.enfileirar(Elemento(raiz_temp.dir))
                else: # se direita eh None
                    ultimo = raiz_temp.esq
                    raiz_temp.esq = None
                    procurar = False
            else: # se esquerda eh None
                ultimo = raiz_temp
                if raiz_temp.pai.esq == raiz_temp:
                    raiz_temp.pai.esq = None
                else: #filho da direita
                    raiz_temp.pai.dir = None
                procurar = False
        self.raiz.identificador = ultimo.identificador
        self.raiz.prioridade = ultimo.prioridade
    
    def ajustar_abaixo(self, raiz_subarvore):
        if raiz_subarvore.esq:
            #se tem filhos esq e dir
            if raiz_subarvore.dir:
                if raiz_subarvore.prioridade > raiz_subarvore.esq.prioridade or raiz_subarvore.prioridade > raiz_subarvore.dir.prioridade: 
                    if raiz_subarvore.esq.prioridade < raiz_subarvore.dir.prioridade:
                        menor = raiz_subarvore.esq
                    else:
                        menor = raiz_subarvore.dir
                    copia_pai = No(raiz_subarvore.identificador, raiz_subarvore.prioridade)
                    raiz_subarvore.identificador = menor.identificador
                    raiz_subarvore.prioridade = menor.prioridade
                    menor.identificador = copia_pai.identificador
                    menor.prioridade = copia_pai.prioridade
                    self.ajustar_abaixo(menor)
            # tem filho esq e nao tem filho dir
            #entao sobe filho esq pro lugar do pai
            elif raiz_subarvore.prioridade > raiz_subarvore.esq.prioridade:
                menor = raiz_subarvore.esq
                copia_pai = No(raiz_subarvore.identificador, raiz_subarvore.prioridade)
                raiz_subarvore.identificador = menor.identificador
                raiz_subarvore.prioridade = menor.prioridade
                menor.identificador = copia_pai.identificador
                menor.prioridade = copia_pai.prioridade
                self.ajustar_abaixo(menor)
                
        
    def preordem(self, raiz_subarvore):
        if raiz_subarvore:
            print(f'{raiz_subarvore.identificador} {raiz_subarvore.prioridade}')
            self.preordem(raiz_subarvore.esq)
            self.preordem(raiz_subarvore.dir)

quantidade, frequencia  = map(int, input().split())
heap = Heap()
contador = 0 #contador para frequencia do processador (frequencia)
for i in range(quantidade):
    identificador, prioridade = input().split()
    prioridade = int(prioridade)
    no = No(identificador, prioridade)
    contador += 1
    heap.inserir(no)
    if contador == frequencia:
        ultimo = heap.buscar_ultimo()
        heap.ajustar_abaixo(heap.raiz)
        contador = 0
heap.preordem(heap.raiz)
