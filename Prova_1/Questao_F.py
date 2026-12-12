import numpy as np
class Bloco:
    def __init__(self, identificador, tam):
        self.identificador = identificador
        self.tamanho = tam
        self.next = None
        
class Memoria:
    def __init__(self, tamanho_total):
        self.head = self.new("0", tamanho_total)
        self.tamanho_total = tamanho_total
        self.memoria_ocupada = 0
        self.memoria_livre = tamanho_total
        
    def new(self, identificador, tamanho):
        bloco = Bloco(identificador, tamanho)
        return bloco
    
    def insert(self, novo_bloco):
        #ou tá toda livre ou toda ocupada
        if self.head.tamanho == self.tamanho_total:
            if self.head.identificador == "0":
                #insere novo bloco no head. A questao garante que será menor que self.tamanho_total
                novo_bloco.next = self.head
                self.head = novo_bloco
                #update memoria free
                novo_bloco.next.tamanho -= novo_bloco.tamanho
                self.update_mem("busy", novo_bloco.tamanho)
            #else: nada acontece pois memoria está toda ocupada
        else:
            #casos em que memoria nao está toda livre nem toda cheia
            #se tiver espaco na memoria para alocar novo bloco (mesmo que esteja em blocos separados)
            if self.memoria_livre >= novo_bloco.tamanho:
                atual = self.head
                #percorre a lista à procura de um bloco com espaço para alocar novo_bloco
                while atual != None:
                    #Caso encontre um bloco vazio (pode ser o primeiro ou nao)
                    if atual.identificador == "0":
                        #caso tenha mais tamanho que o necessario para alocar novo bloco
                        if atual.tamanho > novo_bloco.tamanho:
                            anterior = self.find_prev(atual)
                            
                            if anterior != None:
                                anterior.next = novo_bloco
                            #o erro estava aqui. pois anterior só é None, se anterior=atual=self.head
                            else:
                                self.head = novo_bloco
                            novo_bloco.next = atual
                            atual.tamanho -= novo_bloco.tamanho
                            self.update_mem("busy", novo_bloco.tamanho)
                            break
                        #caso o bloco livre seja do mesmo tamanho a ser inserido
                        elif atual.tamanho == novo_bloco.tamanho:
                            atual.identificador = novo_bloco.identificador
                            self.update_mem("busy", novo_bloco.tamanho)
                            break
                        #caso o tamanho do bloco livre seja menor que o bloco a ser inserido
                        else:
                            #verifica se o restante da memoria livre já nao pode alocar o novo bloco
                            if (self.memoria_livre - atual.tamanho) < novo_bloco.tamanho:
                                break
                            #caso contrario, segue o loop
                    #caso contrario, segue o loop
                    atual = atual.next            
            # else: nada será feito pois nao tem memoria livre suficiente
    
    def libera(self, identificador):
        #nao esquecer do caso 0 X 0 && identificador = X
        atual = self.head
        #para garantir, vou percorrer a lista inteira
        while atual != None:
            #caso encontre o bloco a ser liberado
            if atual.identificador == identificador:
                atual.identificador = "0"
                self.update_mem("free", atual.tamanho)
                #aglutina bloco posterior
                if atual.next != None:
                    if atual.next.identificador == "0":
                        atual.tamanho += atual.next.tamanho
                        atual.next = atual.next.next
                #aglutina bloco anterior, caso exista
                anterior = self.find_prev(atual)
                #aqui tava dando runtime error
                if anterior != None:
                    if anterior.identificador == "0":
                        anterior.tamanho += atual.tamanho
                        anterior.next = atual.next 
                break
            atual = atual.next
            #else: segue o loop
    #busca o no anterior ao no em questao para fazer o link corretamente
    def find_prev(self, bloco):
        atual = self.head
        # bloco é self.head.
        if atual == bloco:
            return None
        else:
            while atual.next != bloco:
                atual = atual.next
        return atual
    #atualiza quantidade de memoria livre ou ocupada de acordo com a funcao (insert ou libera)
    def update_mem(self, operacao, quantidade):
        if operacao == "busy":
            self.memoria_ocupada += quantidade
            self.memoria_livre -= quantidade
        if operacao == "free":
            self.memoria_ocupada -= quantidade
            self.memoria_livre += quantidade
                
    def display(self):
        atual = self.head
        while atual.next != None:
            if atual.identificador == "0":
                print(int(atual.identificador), end=" ")
            else:
                print(atual.identificador, end=" ")
            atual = atual.next
        if atual.identificador == "0":
            print(int(atual.identificador))
        else:
            print(atual.identificador)
        print(self.memoria_ocupada)
        print(self.memoria_livre)
        
tamanho_total, quantidade_operacoes = map(int, input().split())
memoria = Memoria(tamanho_total)
for i in np.arange(quantidade_operacoes):
    operacao, tam, identificador = input().split()
    operacao = int(operacao)
    tam = int(tam)
    if operacao == 1:
        bloco = Bloco(identificador, tam)
        memoria.insert(bloco)
    elif operacao == 0:
        memoria.libera(identificador)
memoria.display()
