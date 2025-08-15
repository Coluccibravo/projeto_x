# glutamato exita o soma --Excitatório
# GABA diminui a atividade neuronal --Inibitório





class Dendritos:
    def __init__(self):
        self.recepcao = [0, 0]  # [glutamato, gaba]

    def recebe_entrada(self, na, cl):
        self.recepcao[0] = na
        self.recepcao[1] = cl

    def enviar_entrada(self):
        return self.recepcao





class Soma:
    def __init__(self):
        self.na = 0   #na = glutamato
        self.cl = 0   #cl = gaba

    def receptor_glutamato(self, activity):
        self.na += activity
        return self.na

    def receptor_gaba(self, activity):
        self.cl += activity
        return self.cl

    def receber_entrada(self, na, cl):
        self.na = self.receptor_glutamato(na)
        self.cl = self.receptor_gaba(cl)

    def calcular_resposta(self):
        if self.na > self.cl:
            return 1
        elif self.na < self.cl:
            return 0




class Axonio:
    def __init__(self):
        self.potencial_acao = 0

    def gerar_potencial(self, impulso):
        if impulso == 1:
            self.potencial_acao = 1
        else:
            self.potencial_acao = 0

    def enviar_potencial(self):
        return self.potencial_acao





class Sinapticos:
    def __init__(self):
        self.neurotransmissores = [0, 0]  # [glutamato, gaba]
        self.potencial_acao = 0

    def enviar_neurotransmissores(self, potencial):
        if potencial == 1:
            self.neurotransmissores[0] = 10
        else:
            self.neurotransmissores[1] = 10
        return self.neurotransmissores

class Neuron:

    def __init__(self, name):
        self.name = name
        self.soma = Soma()
        self.dendritos = Dendritos()
        self.axonio = Axonio()
        self.sinapticos = Sinapticos()

    def criar_neuronio(self, neurotransmissores):
        novo_neuronio = Neuron("N2")
        novo_neuronio.dendritos.recebe_entrada(neurotransmissores[0], neurotransmissores[1])
        novo_neuronio.soma.receber_entrada(neurotransmissores[0], neurotransmissores[1])
        novo_neuronio.axonio.gerar_potencial(novo_neuronio.soma.calcular_resposta())
        novo_neuronio.sinapticos.enviar_neurotransmissores(novo_neuronio.axonio.enviar_potencial())
        return novo_neuronio
    
    def printar_neuronio(self):
        print(f"Nome: {self.name}")
        print(f"Dendritos: {self.dendritos.enviar_entrada()}")
        print(f"Soma: {self.soma.na}, {self.soma.cl}")
        print(f"Axônio: {self.axonio.potencial_acao}")
        print(f"Sinápticos: {self.sinapticos.enviar_neurotransmissores()}")



    def printar_neuronio(self):
        print(f"Nome: {self.name}")
        print(f"Dendritos: {self.dendritos.enviar_entrada()}")
        print(f"Soma: {self.soma.na}, {self.soma.cl}")
        print(f"Axônio: {self.axonio.potencial_acao}")
        print(f"Sinápticos: {self.sinapticos.neurotransmissores}")





n = Neuron.criar_neuronio("n1", [5, 10])
n.printar_neuronio()