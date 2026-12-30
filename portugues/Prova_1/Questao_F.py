import numpy as np
class Bloco:
    def __init__(self, identificador, tamanho):
        self.identificador = identificador
        self.tamanho = tamanho
        self.prox = None
        
class Memoria:
    def __init__(self, tamanho_total):
        self.cabeca = self.criar_bloco("0", tamanho_total)
        self.tamanho_total = tamanho_total
        self.memoria_ocupada = 0
        self.memoria_livre = tamanho_total
        
    def criar_bloco(self, identificador, tamanho):
        bloco = Bloco(identificador, tamanho)
        return bloco
    
    def inserir(self, novo_bloco):
        #ou tá toda livre ou toda ocupada
        if self.cabeca.tamanho == self.tamanho_total:
            if self.cabeca.identificador == "0":
                #insere novo bloco no cabeca. A questao garante que será menor que self.tamanho_total
                novo_bloco.prox = self.cabeca
                self.cabeca = novo_bloco
                #update memoria free
                novo_bloco.prox.tamanho -= novo_bloco.tamanho
                self.atualizar_memoria("ocupar", novo_bloco.tamanho)
            #else: nada acontece pois memoria está toda ocupada
        else:
            #casos em que memoria nao está toda livre nem toda cheia
            #se tiver espaco na memoria para alocar novo bloco (mesmo que esteja em blocos separados)
            if self.memoria_livre >= novo_bloco.tamanho:
                atual = self.cabeca
                #percorre a lista à procura de um bloco com espaço para alocar novo_bloco
                while atual != None:
                    #Caso encontre um bloco vazio (pode ser o primeiro ou nao)
                    if atual.identificador == "0":
                        #caso tenha mais tamanho que o necessario para alocar novo bloco
                        if atual.tamanho > novo_bloco.tamanho:
                            anterior = self.buscar_anterior(atual)
                            
                            if anterior != None:
                                anterior.prox = novo_bloco
                            #o erro estava aqui. pois anterior só é None, se anterior=atual=self.cabeca
                            else:
                                self.cabeca = novo_bloco
                            novo_bloco.prox = atual
                            atual.tamanho -= novo_bloco.tamanho
                            self.atualizar_memoria("ocupar", novo_bloco.tamanho)
                            break
                        #caso o bloco livre seja do mesmo tamanho a ser inserido
                        elif atual.tamanho == novo_bloco.tamanho:
                            atual.identificador = novo_bloco.identificador
                            self.atualizar_memoria("ocupar", novo_bloco.tamanho)
                            break
                        #caso o tamanho do bloco livre seja menor que o bloco a ser inserido
                        else:
                            #verifica se o restante da memoria livre já nao pode alocar o novo bloco
                            if (self.memoria_livre - atual.tamanho) < novo_bloco.tamanho:
                                break
                            #caso contrario, segue o loop
                    #caso contrario, segue o loop
                    atual = atual.prox            
            # else: nada será feito pois nao tem memoria livre suficiente
    
    def libera(self, identificador):
        #nao esquecer do caso 0 X 0 && identificador = X
        atual = self.cabeca
        #para garantir, vou percorrer a lista inteira
        while atual != None:
            #caso encontre o bloco a ser liberado
            if atual.identificador == identificador:
                atual.identificador = "0"
                self.atualizar_memoria("liberar", atual.tamanho)
                #aglutina bloco posterior
                if atual.prox != None:
                    if atual.prox.identificador == "0":
                        atual.tamanho += atual.prox.tamanho
                        atual.prox = atual.prox.prox
                #aglutina bloco anterior, caso exista
                anterior = self.buscar_anterior(atual)
                #aqui tava dando runtime error
                if anterior != None:
                    if anterior.identificador == "0":
                        anterior.tamanho += atual.tamanho
                        anterior.prox = atual.prox 
                break
            atual = atual.prox
            #else: segue o loop
    #busca o no anterior ao no em questao para fazer o link corretamente
    def buscar_anterior(self, bloco):
        atual = self.cabeca
        # bloco é self.cabeca.
        if atual == bloco:
            return None
        else:
            while atual.prox != bloco:
                atual = atual.prox
        return atual
    #atualiza quantidade de memoria livre ou ocupada de acordo com a funcao (inserir ou libera)
    def atualizar_memoria(self, operacao, quantidade):
        if operacao == "ocupar":
            self.memoria_ocupada += quantidade
            self.memoria_livre -= quantidade
        if operacao == "liberar":
            self.memoria_ocupada -= quantidade
            self.memoria_livre += quantidade
                
    def exibir(self):
        atual = self.cabeca
        while atual.prox != None:
            if atual.identificador == "0":
                print(int(atual.identificador), end=" ")
            else:
                print(atual.identificador, end=" ")
            atual = atual.prox
        if atual.identificador == "0":
            print(int(atual.identificador))
        else:
            print(atual.identificador)
        print(self.memoria_ocupada)
        print(self.memoria_livre)
        
tamanho_total, quantidade_operacoes = map(int, input().split())
memoria = Memoria(tamanho_total)
for i in np.arange(quantidade_operacoes):
    operacao, tamanho, identificador = input().split()
    operacao = int(operacao)
    tamanho = int(tamanho)
    if operacao == 1:
        bloco = Bloco(identificador, tamanho)
        memoria.inserir(bloco)
    elif operacao == 0:
        memoria.libera(identificador)
memoria.exibir()
