import random
from neuron import *
from connection import *

def simular_rede(num_neuronios):
    neuronios = []
    conexoes = []

    # 1. Criar neurônios com entradas aleatórias
    for i in range(num_neuronios):
        nome = f"n{i}"
        glut = random.randint(0, 15)  # valores mais altos para glutamato
        gaba = random.randint(0, 15)
        neuronio = Neuron.criar_neuronio_primario(nome, [glut, gaba])
        neuronios.append(neuronio)

    # 2. Criar conexões entre os neurônios
    for i in range(num_neuronios - 1):
        pre = neuronios[i]
        pos = neuronios[i + 1]

        # Reprocessa o neurônio pré-sináptico com suas entradas atuais
        entradas = pre.dendritos.enviar_entrada()
        pre.soma.receber_entrada(entradas[0], entradas[1])
        resposta = pre.soma.calcular_resposta()
        pre.axonio.gerar_potencial(resposta)

        # Envia neurotransmissores corretos com base no novo potencial
        neurotransmissores = pre.sinapticos.enviar_neurotransmissores(pre.axonio.enviar_potencial())

        # Cria a conexão entre neurônios
        conexao = Connection.criar_connection(pre, pos, neurotransmissores)
        conexoes.append(conexao)

        # Atualiza o neurônio pós-sináptico com os neurotransmissores recebidos
        pos.definir_neurotransmissores(conexao.transmitir_neurotransmissores())

    # 3. Exibir resultados dos neurônios
    for i, neuronio in enumerate(neuronios):
        print(f"\nNEURÔNIO {i}")
        neuronio.printar_neuronio()
        print()

    # 4. Exibir conexões
    print("\nCONEXÕES:")
    for conexao in conexoes:
        conexao.printar_connection()
