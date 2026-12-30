import numpy as np

#Questao C - Detector de Plágio
class Letra:
    def __init__(self, valor):
        self.valor = valor
        self.prox = None
class Texto:
    def __init__(self):
         self.cabeca = self.nova_lista()
    
    def nova_lista(self):
        return None
    
    def anexar(self, letra):
        if self.cabeca == None:
            self.cabeca = letra
        else:
            atual = self.cabeca
            while atual.prox != None:
                atual = atual.prox
            atual.prox = letra
    
    def buscar_plagio(self, texto_analisado):
        plagio = False
        letra_original = self.cabeca
        posicao = 0
        while letra_original.prox != None and plagio == False: #primeira camada é o texto do autor (original)
            letra_analisada = texto_analisado.cabeca #aqui dá pra melhorar tbm para nao ficar repetindo toda vez
            if letra_analisada.valor == letra_original.valor: #deu match da 1ª letra do texto a ser analisado com a do texto original
                while letra_analisada.prox != None and letra_original.prox != None:#confere se as proximas letras dao match
                    letra_analisada = letra_analisada.prox
                    letra_original = letra_original.prox #N estou conferindo se os textos terminaram, que daria erra pois objeto seria None
                    if letra_analisada.valor != letra_original.valor:
                        plagio = False
                        break
                    else:#essa repetiçao nao está boa. dá pra melhorar
                        plagio = True
                if letra_analisada.prox == None and plagio == True:
                    break
                elif letra_analisada.prox != None and letra_original.prox == None:
                    plagio = False
                    break
            else:
                letra_original = letra_original.prox
            posicao += 1
        if plagio == True:
            return f"Plagio encontrado na posicao {posicao}!"
        else:
            return "Nenhum plagio detectado!"
        

texto_analisado = Texto()
texto_original = Texto()
for caractere in input():
    letra = Letra(caractere)
    texto_analisado.anexar(letra)
for caractere in input():
    letra = Letra(caractere)
    texto_original.anexar(letra)
print(texto_original.buscar_plagio(texto_analisado))
