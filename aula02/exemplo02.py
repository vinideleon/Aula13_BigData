# O gestor solicitou uma analise para ter uma noção mais clara dos custos dos produtos, considerando não apenas o valor de compra, mas tambem os encargos envolvidos no processo, como impostos, frete e taxas operacionais. O objetivo da analise é obter valores
# de referencia, que ajudem a entender: ate que valor se concentram os produtos de menor custo? qual é o valor central dos custos dos produtos? e a partir de que valor estão os produtos de custo mais elevados? isso permitira uma visão geral da distribuição
# dos custos, facilitando comparções entre produtos e apoiando decisões relacionadas a gestão financeira e precificação.

import pandas as pd
import numpy as np


df_planilha_de_custo = pd.read_csv('./aula02/planilha_de_custos.csv')
print(df_planilha_de_custo.head())

# Preparando os dados
df_planilha_de_custo['Custo Total (R$)'] = (
    df_planilha_de_custo['Preco de Compra (R$)'] + 
    (df_planilha_de_custo['Preco de Compra (R$)'] * df_planilha_de_custo['Imposto (%)'] / 100) + 
    df_planilha_de_custo['Frete (R$)'] +
    df_planilha_de_custo['Taxa Operacional (R$)']
)

print('\n\nExibindo  os Custos dos Produtos')
print(df_planilha_de_custo[['Produto', 'Custo Total (R$)']])

# Numpy
# Biblioteca p/ trabalhar com calculos no python

# Array Numpy - Ganho de performance
array_custo_total = np.array(df_planilha_de_custo['Custo Total (R$)'])
# print(array_custo_total)

media = np.mean(array_custo_total)
mediana = np.median(array_custo_total)



print(f'Média: {media}')
print(f'Mediana: {mediana}')

# medidas de posição
# Obtendo Quartis
q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50) # é igual a mediana 
q3 = np.quantile(array_custo_total, 0.75)

# np.percentile(array_custo_total, 25)
# np.percentile(array_custo_total, 50)
# np.percentile(array_custo_total, 75)


print(f'\n\nQuartis: ')
print(f'Q1: {q1}')
print(f'Q2: {q2}')
print(f'Q3: {q3}')

print('\n\nProdutos com mais custos')
print(df_planilha_de_custo[df_planilha_de_custo['Custo Total (R$)'] > q3])

print('\n\nProdutos com menor custos')
print(df_planilha_de_custo[df_planilha_de_custo['Custo Total (R$)'] < q1])