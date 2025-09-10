class listadePessoas:
    def __init__(self, nome, prox):
        self.nome = nome
        self.prox = prox

class LSE:
    def __init__(self):
        self.cabeca = None #None é vazio ou pode definir uma class
        self.caude = None
        self.tamanho = 0
    
    def inserirInicio(self, nome):
        novo = listadePessoas(nome, None)
        if(self.cabeca == None): #cabeca vasia? ou seja, lista vazia?
            self.cabeca = novo
            self.cauda = novo
        else:
            novo.prox = self.cabeca
            self.cabeca = novo
        self.tamanho += 1
    
    def inserirFim(self, nome):
        novo = listadePessoas(nome, None)
        if(self.cabeca == None): #cabeca vasia? ou seja, lista vazia?
            self.inserirInicio(nome)
        else:
            #incerção sem cauda, ou seja, complexidade 0(n)
            #aux = self.cabeca
            #while(aux.prox != None):
            #    aux = aux.prox
            #aux.prox = novo
            self.cauda.prox = novo
            self.cauda = novo
    
    def imprimir(self):
        aux = self.cabeca
        while(aux != None and aux.prox !=None):
            print(aux.nome + "\n")
            aux = aux.prox
        if(aux!=None):
            print(aux.nome + "\n")
        print("------------------------------")
    
    def inserirIndice(self, indice, nome):
        novo = listadePessoas(nome, None)
        if(self.cabeca == None or indice == 0):
            #minha lista esta vazia, estou inserindo no indece que eu queroi
           self.inserirInicio(nome) 
        elif(self.tamanho <= indice):
            self.inserirFim(nome)
        else:
            i = 0
            auxiliar = self.cabeca
            while(i < indice - 1):
                i += 1
                auxiliar = auxiliar.prox
            #agora eu estou na posição anterior que eu quero adicionar
            novo.prox = auxiliar.prox
            auxiliar.prox = novo
            self.tamanho += 1
    
    def tamnho(self):
        return self.tamanho
    
    def removerInicio(self):
        if(self.cabeca == None):
            print("lista vazia")
        else:
            aux = self.cabeca
            self.cabeca = aux.prox
            aux.prox = None
            self.tamanho -= 1
    
    def removerIndice(self, indice):
        if(self.cabeca == None):
            print("lista vazia!")
        elif(indice == 0):
            self.removerInicio()
        elif(indice >= self.tamanho):
            self.removerFinal()
        else:
            aux = self.cabeca
            conte = 0
            while(conte < indice -1):
                aux = aux.prox
                conte +=1
            rem = aux.prox
            aux.prox = rem.prox
            rem.prox = None
            self.tamanho -= 1
    
    def removerFinal(self):
        if(self.cabeca == None):
            print("lista vazia")
        elif(self.tamanho == 1):
            self.removerInicio()
        else:
            aux = self.cabeca
            while(aux.prox.prox != None):
                aux = aux.prox
            aux.prox = None
            self.cauda = aux
            self.tamanho -= 1

lista = LSE()
lista.inserirInicio("Ana")
lista.inserirFim("Anderson")
lista.inserirInicio("arthur")
lista.inserirIndice(1, "João")
lista.imprimir()
lista.removerIndice(2)
lista.imprimir()
lista.inserirInicio("Julia")
lista.imprimir()
lista.removerFinal()
lista.imprimir()

