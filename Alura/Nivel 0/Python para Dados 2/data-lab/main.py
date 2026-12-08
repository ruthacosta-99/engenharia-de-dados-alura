import math
import random
import numpy as np
import matplotlib.pyplot as plt

from dados import nomes_amostras
from dados import categorias


#CRIA O DICIONARIO EXPERIMENTO
experimento = []

for nome in nomes_amostras:
   experimento.append({
        "nome": nome,
        "codigo": random.randint(1000, 9999),
        "valor": random.randint(1, 100),
        "categoria": random.choice(categorias) 

    })

#ACRESCENTAR NOVA CHAVE EM CADA DICIONÁRIO DO EXPERIMENTO
for i in experimento:
    i['raiz'] = math.sqrt(i['valor'])
   
#LISTA CONTENDO APENAS 'VALOR' DAS AMOSTRAS
valores = []
for i in experimento:
    valores.append(i["valor"])

#CONTAGEM DE CATEGORIAS
contagem_categorias = {}

for i in experimento:
    categoria = i['categoria']
    if categoria in contagem_categorias:
        contagem_categorias[categoria] += 1
    else:
        contagem_categorias[categoria] = 1

#MENU PRINCIPAL
while True:
    print("MENU PRINCIPAL")
    print("1 - Visualizar amostras")
    print("2 - Ver resumo das amostras")
    print("3 - Fazer contagem")
    print("4 - Calcular área da placa")
    print("5 - Sortear amostras")
    print("6 - Analisar com NumPy")
    print("7 - Criar gráfico com Matplotlib")
    print("8 - Relatório por categoria")
    print("0 - Sair")
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        print("AMOSTRAS GERADAS")
        print("--------------------")
        for i in experimento:
            print(f"Amostra: {i['nome']}")
            print(f"Código: {i['codigo']}")
            print(f"Valor: {i['valor']}")
            print(f"Categoria: {i['categoria']}")
            print(f"Raiz do valor: {i['raiz']:.2f}")
            print("")
    elif opcao == "2":
        print("📊 RESUMO DAS AMOSTRAS")
        print("--------------------")
        print(f"Total de amostras: {len(valores)}")
        print(f"Soma dos valores: {sum(valores)}")
        print(f"Valor mínimo: {min(valores)}")
        print(f"Valor máximo: {max(valores)}")
        print(f"Valor médio: {sum(valores) / len(valores):.2f}")
        print("")
    elif opcao == "3":
        adicionar_contagem = "s"
        while adicionar_contagem == "s":
            tipo_contagem = input(
                "Digite o tipo de contagem desejada: (1-categoria | 2-raiz): "
            ).strip().lower()

            if tipo_contagem == "1":
                print("📋 CONTAGEM POR CATEGORIA")
                print("--------------------")
                for categoria, quantidade in contagem_categorias.items():
                    print(f"{categoria}: {quantidade}")

            elif tipo_contagem == "2":
                amostras_raiz_inteira = []
                for amostra in experimento:
                    if amostra["raiz"].is_integer():
                        amostras_raiz_inteira.append(amostra)

                print("📋 CONTAGEM POR RAIZ INTEIRA")
                print("--------------------")
                if not amostras_raiz_inteira:
                    print("Nenhuma amostra possui raiz inteira.")
                else:
                    for amostra in amostras_raiz_inteira:
                        print(
                            f"Amostra: {amostra['nome']}, "
                            f"Raiz: {amostra['raiz']:.2f}"
                        )
            else:
                print("Tipo de contagem inválido.")

            adicionar_contagem = input(
                "Deseja adicionar outra contagem? (s/n): "
            ).strip().lower()
    elif opcao == "4":
        calcular_outra = "s"
        while calcular_outra == "s":
            raio = float(input("Digite o raio da placa: "))
            area = math.pi * math.pow(raio, 2)
            print(f"A área da placa é: {area:.2f}")

            calcular_outra = input(
             "Deseja calcular a área de outra placa? (s/n): "
            ).strip().lower()

    elif opcao == "5":
        calcular_outra = "s"
        while calcular_outra == "s":
            quantidade_sorteio = int(input("Digite a quantidade de amostras a serem sorteadas: "))
            if quantidade_sorteio > len(experimento) or quantidade_sorteio < 1:
                print("Não é possível sortear essa quantidade de amostras.")
                continue
            else:
                sorteio = random.sample(experimento, k=quantidade_sorteio)
                print("Amostras sorteadas:")
                for amostra in sorteio:
                    print(f"- {amostra['nome']}")
            calcular_outra = input(
             "Deseja realizar outro sorteio? (s/n): "
             ).strip().lower()

    elif opcao == "6":
        vetor = np.array(valores)
        media = np.mean(vetor)
        mediana = np.median(vetor)
        desvio_padrao = np.std(vetor)
        maior = np.max(vetor)
        menor = np.min(vetor)

        print("📊 ANÁLISE COM NUMPY")
        print(f"Média dos valores: {media:.2f}")
        print(f"Mediana dos valores: {mediana:.2f}")
        print(f"Desvio padrão dos valores: {desvio_padrao:.2f}")
        print(f"Maior valor: {maior}")
        print(f"Menor valor: {menor}")

    elif opcao == "7":
        nomes = [amostra["nome"] for amostra in experimento]

        plt.bar(nomes, valores)

        plt.title("Valores das amostras")
        plt.xlabel("Nomes")
        plt.ylabel("Valor")
        plt.show()
        
    elif opcao == "8":
        for categoria in categorias:
            valor_categoria = [amostra['valor'] for amostra in experimento if amostra["categoria"] == categoria]

            quantidade = len(valor_categoria)
            
            if quantidade > 0:
                media = sum(valor_categoria) / quantidade
            else:
                media = 0
                
            print("")
            print(f"Categoria: {categoria}")
            print(f"Quantidade: {quantidade}")
            print(f"Valores: {valor_categoria}")
            print(f"Média: {media:.2f}")
            print("--------------------")
        
    elif opcao == "0":
        print("Programa encerrado.")
        break
    else:
        print("Opção inválida. Tente novamente.")