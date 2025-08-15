from neuron import *

class Connection:
    def __init__(self):
        self.pre = 0
        self.sin = 0
        self.neurotransmissores = [0,0]

    @classmethod
    def criar_connection(self, presinaptico, sinaptico, neurotransmissores):
        new_connection = Connection()
        new_connection.pre = presinaptico
        new_connection.sin = sinaptico
        new_connection.neurotransmissores = neurotransmissores
        return new_connection
    
    def printar_connection(self):
        print(f"Pré-Sináptico: {self.pre.name}")
        print(f"Sináptico: {self.sin.name}")
        print(f"Neurotransmissores[Glutamato, Gaba]: {self.neurotransmissores}")

    def transmitir_neurotransmissores(self):
        return self.neurotransmissores