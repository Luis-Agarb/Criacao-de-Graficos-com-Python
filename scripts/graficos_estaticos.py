import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import seaborn as sns

#Leitura do arquivo
df = pd.read_csv('../arquivos de dados/ecommerce_estatistica.csv')

#Remover valores nulos
df = df.dropna()

#Estilo de gráficos
sns.set_style("whitegrid")

# 1 Histograma
plt.figure(figsize=(10,5))
n, bins, patches = plt.hist(df['Preço'], bins=20)
plt.title('Distribuição dos Preços')
plt.xlabel('Preço')
plt.ylabel('Frequência')
ax = plt.gca()  # Pega o eixo atual
ax.xaxis.set_major_locator(MultipleLocator(30))  # X de 10 em 10
ax.yaxis.set_major_locator(MultipleLocator(10))   # Y de 1 em 1
for freq, barra in zip(n, patches):
    plt.text(
        barra.get_x() + barra.get_width()/2,
        freq,
        int(freq),
        ha='center',
        va='bottom'
    )
plt.show()


# 2 Gráfico de Dispersão
plt.figure(figsize=(10,5))
plt.scatter(df['Preço'], df['Qtd_Vendidos_Cod'])
plt.title('Preço x Quantidade Vendida')
plt.xlabel('Preço')
plt.ylabel('Quantidade Vendida')
plt.yscale('log')
plt.show()

# 3 Mapa de calor
plt.figure(figsize=(10,5))
sns.heatmap(
    df[['Preço','Desconto','Nota','N_Avaliações','Qtd_Vendidos_Cod']].corr(),
    annot=True,
    cmap='coolwarm'
)
plt.title('Mapa de Calor das Correlações')
plt.show()

# 4 Gráfico de Barras
media_categoria = df.groupby('Gênero')['Preço'].mean()
ax = media_categoria.plot(kind='bar', figsize=(12,7))
plt.title('Preço Médio por Gênero')
plt.xlabel('Gênero')
plt.ylabel('Preço Médio')
ax.bar_label(ax.containers[0], fmt='R$ %.2f', padding=3)
plt.tight_layout()
plt.show()

# 5 Gráfico de Pizza

# Conta os produtos por gêneros
contagem = df['Gênero'].value_counts()

# Agrupa categorias com menos de 5 produtos em "Outros"
outros = contagem[contagem < 5].sum()
contagem = contagem[contagem >= 5]

if outros > 0:
    contagem['Outros'] = outros

plt.figure(figsize=(8,8))

plt.pie(
    contagem,
    labels=contagem.index,
    autopct='%1.1f%%',
    startangle=90,
    pctdistance=0.75
)

plt.title('Distribuição dos Produtos por Gênero')
plt.tight_layout()
plt.show()


# 6 Gráfico de Densidade

plt.figure(figsize=(8,5))
sns.kdeplot(df['Preço'], fill=True)
plt.title('Densidade dos Preços')
plt.xlabel('Preço')
plt.ylabel('Densidade')
plt.show()


# 7 Gráfico de Regressão

plt.figure(figsize=(8,5))
sns.regplot(
    x='Preço',
    y='Qtd_Vendidos_Cod',
    data=df
)
plt.title('Regressão Linear: Preço x Quantidade Vendida')
plt.xlabel('Preço')
plt.yscale('log')
plt.ylabel('Quantidade Vendida')
plt.show()