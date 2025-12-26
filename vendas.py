import pandas as pd
import os

def limpar_tela():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

limpar_tela()

# Le o arquivo da planilha e salva em uma variável
df_vendas = pd.read_excel('PlanilhaVendas.xlsx')
print('>> Lendo o arquivo...\n')

# Calcula a receita de cada venda.
df_vendas['Receita_Venda'] = df_vendas['Quantidade'] * df_vendas['Preço unitário']
# Calcula o produto mais vendido(em Quantidade) e armazena em "vendas_por_produto"
# usa groupby para agrupar todos por "ID do produto", somando por Quantidade "sum()" para obter o valor
# total vendido de cada produto
vendas_por_produto = df_vendas.groupby('ID do produto')['Quantidade'].sum().idxmax()
print(f'ID do produto mais vendido: {vendas_por_produto}')

# Receita total pro Região
# Agrupa em uma variável 'vendas_por_regiao' a região, somando a 'Recita_Venda'
vendas_por_regiao = df_vendas.groupby('Região')['Receita_Venda'].sum()
# Após isto, imprime o resultado ordenado
print('\n----------- Maiores Vendas por Região --------------')
print(vendas_por_regiao.sort_values(ascending=False))

# Calcular dia com maior número de vendas
# Cria uma nova coluna chamada 'Dia' na planilha 'df_vendas'. '.dt.date' garante
# que conte apenas o dia, não o horário
df_vendas['Dia'] = df_vendas['Data da venda'].dt.date
vendas_por_dia = df_vendas['Dia'].value_counts().idxmax()
print('\n--------- Dia com maior contagem de vendas ----------')
print(f' Dia com maior número de vendas: {vendas_por_dia}')

# ===================================
#--------- Gerando Relatório --------
#====================================

# Agrupa a planilha de vendas pelo 'ID do produto' e usa o método '.agg()' para calcular
# duas coisas ao mesmo tempo: A soma da 'Quantidade' e a soma da 'Receita de venda'
# relatorio_df = df_vendas.groupby('ID do produto').agg(quantidade_total_vendida = ('Quantidade', 'sum'), receita_total = ('Receita de venda', 'sum'))
relatorio_df = df_vendas.groupby('ID do produto').agg({
        'Quantidade': 'sum', 
        'Receita_Venda': 'sum'
    }).reset_index() # Reseta o indice, para garantir que o arquivo final tenha 3 colunas
# Ordena o relatorio pela coluna de soma da receita em ordem decrescente e
# Armazena o resultado da ordenação de volta em relatorio_df
relatorio_df = relatorio_df.sort_values(by='Receita_Venda', ascending=False)
print(f'\n------------ RELÁTORIO -----------')
print(f"{relatorio_df}")
# Salva o data frame ordenado no arquivo 'relatorio_vendas.xlsx' para evitar coluna de indice
relatorio_df.to_excel('relatorio_vendas.xlsx', index=False)