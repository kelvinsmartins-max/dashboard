import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff  # Importação necessária para o gráfico de densidade
from dash import Dash, html, dcc

# 1. CARREGAR OS DADOS
try:
    df = pd.read_csv('c:/Users/kelvi/OneDrive/Documentos/EBAC/ecommerce_estatistica.csv')
except FileNotFoundError:
    print("Erro: Arquivo não encontrado no caminho especificado.")

# 2. INICIALIZAR A APLICAÇÃO DASH
app = Dash(__name__)

# --- 3. CRIAÇÃO DOS GRÁFICOS ---

# A. Histograma de Preços
fig_hist = px.histogram(df, x="Preço_MinMax", 
                        title="Distribuição de Preços (Frequência)",
                        color_discrete_sequence=['#636EFA'])

# B. Dispersão: Avaliações vs Vendas (Sem a linha OLS temporariamente para garantir que rode)
fig_scatter = px.scatter(df, x="N_Avaliações_MinMax", y="Qtd_Vendidos_Cod", 
                         title="Relação: Avaliações x Qtd Vendas",
                         hover_data=['Marca'])

# C. Pizza: Proporção por Gênero
fig_pizza = px.pie(df, names="Gênero", title="Distribuição de Vendas por Gênero")

# D. Barras: Top 10 Marcas
top_marcas = df['Marca'].value_counts().head(10).reset_index()
fig_bar = px.bar(top_marcas, x='count', y='Marca', orientation='h', 
                 title="Top 10 Marcas no E-commerce", 
                 color='count', color_continuous_scale='Viridis')

# E. Gráfico de Densidade (KDE) - ALTERADO PARA EVITAR O ERRO
# Criamos usando figure_factory que é mais estável para densidade
hist_data = [df['Preço_MinMax'].dropna()] # Remove valores nulos para evitar erro
group_labels = ['Densidade de Preço']
fig_kde = ff.create_distplot(hist_data, group_labels, show_hist=False, show_rug=False)
fig_kde.update_layout(title_text='Curva de Densidade de Preços')

# F. Mapa de Calor (Correlação)
corr = df.select_dtypes(include=['float64', 'int64']).corr()
fig_heat = px.imshow(corr, text_auto=True, aspect="auto", 
                     title="Mapa de Calor: Correlações Estatísticas", 
                     color_continuous_scale='RdBu_r')

# --- 4. LAYOUT DA PÁGINA ---
app.layout = html.Div(style={'fontFamily': 'Arial', 'padding': '20px'}, children=[
    html.H1("Dashboard de Análise E-commerce", style={'textAlign': 'center'}),
    
    html.Div([
        dcc.Graph(figure=fig_hist),
        dcc.Graph(figure=fig_kde),
        dcc.Graph(figure=fig_scatter),
        dcc.Graph(figure=fig_pizza),
        dcc.Graph(figure=fig_bar),
        dcc.Graph(figure=fig_heat)
    ])
])

# --- 5. RODAR O SERVIDOR ---
if __name__ == '__main__':
    # Usando app.run para compatibilidade com versões novas
    app.run(debug=True)