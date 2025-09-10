class Pessoa:
    def __init__(self, nome):
        self.nome = nome
        self.prox = None
        self.ant = None
class LDE:
    def __init__(self):
        self.cabeca = None
        self.cauda = None
        self.tamanho = 0
    
    def inserirInicio(self, nome):
        novo = Pessoa(nome)
        if(self.cabeca == None):
            self.cabeca = novo
            self.cauda = novo
            self.tamanho += 1
        else:
            novo.prox = self.cabeca
            self.cabeca.ant = novo
            self.cabeca = novo
            self.tamanho += 1

    def inserirFinal(self, nome):
        novo = Pessoa(nome)
        # A lista está vazia?
        if(self.cabeca == None):
            self.inserirInicio(nome)
            # A lista tem alguma coisa
        else:
            self.cauda.prox = novo
            novo.ant = self.cauda
            self.cauda = novo
            self.tamanho += 1

    def inserirIndice(self, nome, indice):
        novo = Pessoa(nome)
        if(self.cabeca == None or indice == 0):
            self.inserirInicio(nome)
            # A lista está vazia
        elif(indice >= self.tamanho):
            self.inserirFinal(nome)
        else:
            i = 0
            aux = self.cabeca
            while(i < indice -1):
                aux = aux.prox
                i += 1
            novo.ant = aux
            novo.prox = aux.prox
            #(novo.prox)ant
            novo.prox.ant = novo
            aux.prox = novo
            self.tamanho += 1
    
    def removerInicio(self):
        if(self.cabeca == None):
            print("A lista está vazia, não pode remover")
        elif(self.cauda == self.cabeca):
            self.cauda = None
            self.cabeca = None
        else:
            self.cabeca = self.cabeca.prox
            (self.cabeca.ant).prox = None
            self.cabeca.ant = None
            self.tamanho -= 1
        
    def removerFinal(self):
        if(self.cabeca == None or self.cabeca == self.cauda):
            self.removerInicio()
        else:
            self.cauda = self.cauda.ant
            self.cauda.prox.ant = None
            self.cauda.prox = None
            self.tamanho -= 1
    
    def removerIndice(self, indice):
        if(indice == 0 or self.cabeca == None):
            self.removerInicio()
        elif(indice >= self.tamanho):
            self.removerFinal()
        else:
            i = 0
            aux = self.cabeca
            while(i < indice -1):
                i += 1
                aux = aux.prox
            rem = aux.prox
            aux.prox = rem.prox
            #A linha de cima é o mesmo que, aux.prox = aux.prox.prox
            aux.prox.ant.ant = None
            #A linha de cime é o mesmo que, rem.ant =  None
            aux.prox.ant.prox = None
            #A linha de cima é o mesmo que, rem.prox = None
            aux.prox.ant = aux
            self.tamanho -= 1
            