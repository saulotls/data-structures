import numpy as np

#Questao C - Detector de Plágio
class Letra:
    def __init__(self, valor):
        self.valor = valor
        self.next = None
class Texto:
    def __init__(self):
         self.head = self.new_list()
    
    def new_list(self):
        return None
    
    def append(self, letra):
        if self.head == None:
            self.head = letra
        else:
            atual = self.head
            while atual.next != None:
                atual = atual.next
            atual.next = letra
    
    def find_plagio(self, texto_analisado):
        plagio = False
        letra_original = self.head
        posicao = 0
        while letra_original.next != None and plagio == False: #primeira camada é o texto do autor (original)
            letra_analisada = texto_analisado.head #aqui dá pra melhorar tbm para nao ficar repetindo toda vez
            if letra_analisada.valor == letra_original.valor: #deu match da 1ª letra do texto a ser analisado com a do texto original
                while letra_analisada.next != None and letra_original.next != None:#confere se as proximas letras dao match
                    letra_analisada = letra_analisada.next
                    letra_original = letra_original.next #N estou conferindo se os textos terminaram, que daria erra pois objeto seria None
                    if letra_analisada.valor != letra_original.valor:
                        plagio = False
                        break
                    else:#essa repetiçao nao está boa. dá pra melhorar
                        plagio = True
                if letra_analisada.next == None and plagio == True:
                    break
                elif letra_analisada.next != None and letra_original.next == None:
                    plagio = False
                    break
            else:
                letra_original = letra_original.next
            posicao += 1
        if plagio == True:
            return f"Plagio encontrado na posicao {posicao}!"
        else:
            return "Nenhum plagio detectado!"
        

texto_analisado = Texto()
texto_original = Texto()
for caractere in input():
    letra = Letra(caractere)
    texto_analisado.append(letra)
for caractere in input():
    letra = Letra(caractere)
    texto_original.append(letra)
print(texto_original.find_plagio(texto_analisado))
