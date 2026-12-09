# O gerente de uma loja de roupas precisa analisar os resultados das vendas do mês para apresentar um relatório à direção da empresa. A loja possui uma planilha com informações sobre os produtos vendidos, 
# quantidade de unidades comercializadas, preços, faturamento total e nível de satisfação dos clientes. Antes da reunião, o gerente precisa verificar os registros da planilha para conferir os dados, descobrir quantas unidades foram vendidas
# no período, calcular a média de preços dos produtos, identificar o maior valor e o menor valor de faturamento, expor os produtos que receberam avaliações baixas dos clientes e exibir apenas os produtos com faturamento acima da média. 

import pandas as pd

df_vendas = pd.read_excel('./aula02/vendas_roupas.xlsx')

print(df_vendas)

# Unidades Totais vendidas
print('\n\nTotal de unidades vendidas: ')
print(f'Total de unidades vendidas: {df_vendas['Unidades Vendidas'].sum()}')

# Media de preço dos produtos
print('\n\nMedia de preço dos produtos: ')
print(f'Valor: R$ {round(df_vendas["Faturamento Total (R$)"].mean(), 2)}')

# Maior Valor
print('\n\nMaior Valor do Faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].max()}')

# Menor Valor
print('\n\nMenor Valor do Faturamento')
print(f'Valor: R$ {df_vendas['Faturamento Total (R$)'].min()}')

# Nivel de satisfação baixo
print('\n\nProdutos com Nivel de Satisfação Baixo')
print(df_vendas[df_vendas['Satisfacao'] == "BAIXO"])

# Faturamento Acima da Media
media = df_vendas['Faturamento Total (R$)'].mean()
print('\n\nValores acima da media: ')
print(df_vendas[df_vendas['Faturamento Total (R$)'] > media])
