#mini-heap para simular um gerenciador de processos
#quanto menor o valor da prioridade, mais alta ela é
#coloca o menor na raiz e o retira
#depois põe o último nó no lugar dele
#ajusta para baixo comparando as prioridades

#a fazer
    #ajustar para baixo

class No:
    def __init__(self, identificador, prioridade):
        self.identificador = identificador
        self.prioridade = prioridade #prioridade
        self.esq = None
        self.dir = None
        self.pai = None

class NoFila:
    def __init__(self, no):
        self.no = no
        self.prox = None

class Fila:
    def __init__(self):
        self.inicio = None

    def enfileirar(self, no):
        if self.inicio is None:
            self.inicio = no
        else:
            atual = self.inicio
            while atual.prox:
                atual = atual.prox
            atual.prox = no
    def desenfileirar(self):
        if self.inicio:
            removido = self.inicio
            self.inicio = self.inicio.prox
            return removido
        
class MiniHeap:
    def __init__(self):
        self.raiz = None

    def inserir(self, no):
        if self.raiz == None:
            self.raiz = no
        else:
            self.inserir_subarvore(no)
    
    def inserir_subarvore(self, no):
        ultima_raiz = self.ultima_raiz()
        if not ultima_raiz.esq:
            ultima_raiz.esq = no
        elif not ultima_raiz.dir: #elif redundante
            ultima_raiz.dir = no
        no.pai = ultima_raiz
        self.ajustar_acima(no)

    def ajustar_acima(self, no): #se a prioridade do pai > a do filho, troca. Recursivo
        if no.pai:
            if no.prioridade < no.pai.prioridade:
                copia_filho = No(no.pai.identificador, no.pai.prioridade)
                #troca
                no.pai.identificador = no.identificador
                no.pai.prioridade = no.prioridade
                no.identificador = copia_filho.identificador
                no.prioridade = copia_filho.prioridade
                self.ajustar_acima(no.pai)

    def ultima_raiz(self): #busca o último elemento do Heap
        fila = Fila()
        fila.enfileirar(NoFila(self.raiz))
        #procura, nível a nível, um nó do heap com posição vazia
        while 1:
            raiz_temp = (fila.desenfileirar()).no
            if raiz_temp.esq:
                fila.enfileirar(NoFila(raiz_temp.esq))
                if raiz_temp.dir:
                    fila.enfileirar(NoFila(raiz_temp.dir))
                else: #posição vazia à direita
                    return raiz_temp
            else: #posição vazia à esquerda
                return raiz_temp
            
    def ultimo_no(self): #busca o último elemento do Heap
        fila = Fila()
        fila.enfileirar(NoFila(self.raiz))
        #procura o último nó do heap, nível a nível
        while 1:
            raiz_temp = (fila.desenfileirar()).no
            if raiz_temp.esq:
                fila.enfileirar(NoFila(raiz_temp.esq))
                if raiz_temp.dir:
                    fila.enfileirar(NoFila(raiz_temp.dir))
                else: #fim do heap
                    ultimo = fila.inicio
                    while ultimo.prox:
                        ultimo = ultimo.prox
                    return ultimo.no
            else: #fim do heap
                ultimo = fila.inicio
                while ultimo.prox:
                    ultimo = ultimo.prox
                return ultimo.no
            
    def trocar_raiz(self):
        ultimo_no = self.ultimo_no()
        identificador = ultimo_no.identificador
        prioridade = ultimo_no.prioridade
        #retira o último nó do heap
        if ultimo_no.pai.dir == ultimo_no:
            ultimo_no.pai.dir = None
        elif ultimo_no.pai.esq == ultimo_no: #elif redundante
            ultimo_no.pai.esq = None
        #troca
        self.raiz.identificador = identificador
        self.raiz.prioridade = prioridade

    #se a prioridade de um filho (esquerdo ou direito) < a do pai, troca. Recursivo
    def ajustar_abaixo(self, raiz):
        if raiz.esq:
            if raiz.dir:
                if raiz.prioridade > raiz.esq.prioridade or raiz.prioridade > raiz.dir.prioridade:
                    if raiz.esq.prioridade < raiz.dir.prioridade:
                        menor = raiz.esq
                    else:
                        menor = raiz.dir
                    copia_pai = No(raiz.identificador, raiz.prioridade)
                    raiz.identificador = menor.identificador
                    raiz.prioridade = menor.prioridade
                    menor.identificador = copia_pai.identificador
                    menor.prioridade = copia_pai.prioridade
                    self.ajustar_abaixo(menor)
            elif raiz.prioridade > raiz.esq.prioridade:
                menor = raiz.esq
                copia_pai = No(raiz.identificador, raiz.prioridade)
                raiz.identificador = menor.identificador
                raiz.prioridade = menor.prioridade
                menor.identificador = copia_pai.identificador
                menor.prioridade = copia_pai.prioridade
                self.ajustar_abaixo(menor)

    def preordem(self, raiz):
        if raiz:
            print(f'{raiz.identificador}', end=" ")
            self.preordem(raiz.esq)
            self.preordem(raiz.dir)

#principal
quantidade, frequencia  = map(int, input().split())
heap = MiniHeap()
contador = 0
for i in range(quantidade):
    identificador, prioridade = input().split()
    no = No(identificador, int(prioridade))
    contador += 1
    heap.inserir(no)
    if contador == frequencia:
        heap.trocar_raiz()
        heap.ajustar_abaixo(heap.raiz)
        contador = 0
heap.preordem(heap.raiz)