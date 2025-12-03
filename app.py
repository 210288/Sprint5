import pandas as pd
import plotly.express as px
import streamlit as st

# Lendo os dados
# ATENÇÃO: O nome do arquivo aqui deve ser idêntico ao que está na sua pasta
car_data = pd.read_csv(r'C:\Users\lucia\Desktop\SPRINT5PROJETO\Sprint5\vehicles.csv') 

# Título
st.header('Dashboard de Vendas de Carros')

# Botão 1: Histograma
build_histogram = st.button('Criar Histograma')

if build_histogram:
    st.write('Criando um histograma para a coluna odometer')
    fig = px.histogram(car_data, x="odometer")
    st.plotly_chart(fig, use_container_width=True)

# Botão 2: Gráfico de Dispersão
build_scatter = st.button('Criar Gráfico de Dispersão')

if build_scatter:
    st.write('Criando gráfico de dispersão: Preço vs. Odômetro')
    fig_scatter = px.scatter(car_data, x="odometer", y="price")
    st.plotly_chart(fig_scatter, use_container_width=True)