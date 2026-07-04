import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv('../arquivos de dados/ecommerce_estatistica.csv')
lista_generos = df['Gênero'].unique()

# Histograma
def histograma(df):
    hist = px.histogram(df, x='Preço', nbins=30)
    hist.update_layout(
        title='Distribuição de Preços',
        xaxis_title = 'Preço',
        yaxis_title = 'Quantidade'
    )
    hist.update_traces(
        marker_line_color='white',
        marker_line_width=0.05
    )
    return hist

def grafico_dispersao(df):
    disp = px.scatter(df, x='Preço', y="Qtd_Vendidos_Cod", title="Preço x Quantidade Vendida")
    disp.update_layout(
        xaxis_title = "Preço",
        yaxis_title = "Quantidade Vendida"
    )
    disp.update_yaxes(type='log')
    return disp

def mapa_de_calor(df):
    corr = df[['Preço', 'Desconto', 'Nota', 'N_Avaliações', 'Qtd_Vendidos_Cod']].corr()
    mapa = px.imshow(corr, text_auto='.2f', color_continuous_scale='RdYlGn')
    mapa.update_layout( title = 'Mapa de Correlação')
    return mapa

def grafico_barras(df):
    media_categoria = df.groupby('Gênero')['Preço'].mean()
    barr = px.bar(media_categoria)
    barr.update_layout(title = 'Preço Médio Por Categoria de Gênero',
                       xaxis_title= 'Gênero',
                       yaxis_title= 'Preço'
                       )
    return barr

def grafico_pizza(df):
    contagem = df['Gênero'].value_counts()

    outros = contagem[contagem < 5].sum()
    contagem = contagem[contagem >= 5]

    if outros > 0:
        contagem['Outros'] = outros

    pizza = px.pie(
        values=contagem.values,
        names=contagem.index,
        title='Distribuição dos Produtos por Gênero'
    )

    pizza.update_traces(
        textposition='inside',
        textinfo='percent+label'
    )

    return pizza

def grafico_densidade(df):
    densidade = ff.create_distplot(
        [df['Preço']],
        ['Preço'],
        show_hist=False,
        show_rug=False
    )
    densidade.update_layout(title='Densidade dos Preços',
                            xaxis_title= 'Preços',
                            yaxis_title='Concentração dos preços')
    return densidade

def grafico_regressao(df):

    fig = px.scatter(
        df,
        x='Preço',
        y='Qtd_Vendidos_Cod',
        trendline='ols',
        title='Regressão Linear: Preço x Quantidade Vendida'
    )

    fig.update_yaxes(type='log')

    fig.update_layout(
        xaxis_title='Preço',
        yaxis_title='Quantidade Vendida'
    )

    return fig

def cria_app():
    app = Dash(__name__)
    app.layout = html.Div(
        [
            html.H1('Gráficos iterativos'),
            html.H2('Histograma'),
            dcc.Graph(id='id_histograma', figure=histograma(df)),
            html.H2('Dispersão'),
            dcc.Graph(id='id_dispersão', figure=grafico_dispersao(df)),
            html.H2('Mapa'),
            dcc.Graph(id='id_mapa', figure=mapa_de_calor(df)),
            dcc.Checklist(
                id='id_checklist_genero',
                options=[
                    {'label': genero, 'value': genero}
                    for genero in lista_generos
                ],
                value=list(lista_generos),  # começa com todos selecionados
                inline=True
            ),
            html.H2('Gráfico de Barras'),
            dcc.Graph(id='id_barras', figure=grafico_barras(df)),
            html.H2('Gráfico de Pizza'),
            dcc.Graph(id='id_pizza', figure=grafico_pizza(df)),
            html.H2('Gráfico Densidade'),
            dcc.Graph(id='id_grafico_densidade', figure=grafico_densidade(df)),
            html.H2('Gráfico de Regressão'),
            dcc.Graph(id='id_regressao', figure=grafico_regressao(df)),
        ]
    )

    return app

if __name__ == '__main__':
    app = cria_app()

    @app.callback(
        Output('id_barras', 'figure'),
        Input('id_checklist_genero', 'value'),
    )
    def atualizar_grafico_barra(genero):
        genero_filtro = df[df['Gênero'].isin(genero)]
        return grafico_barras(genero_filtro)

    @app.callback(
        Output('id_pizza', 'figure'),
        Input('id_checklist_genero', 'value'),
    )
    def atualizar_grafico_pizza(genero):
        genero_filtro = df[df['Gênero'].isin(genero)]
        return grafico_pizza(genero_filtro)

    app.run(debug=True)
