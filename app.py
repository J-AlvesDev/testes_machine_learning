import streamlit as st
import pandas as pd
from sklearn import linear_model

df = pd.read_csv('pizzas.csv')

model = linear_model.LinearRegression()
x = df[['diametro']]
y = df['preco']
model.fit(x,y)

st.title('Previsão de Preço de Pizzas')# título do aplicativo
st.divider() #criar uma linha/divisão
diam = st.number_input('digite o diametro desejado da sua pizza: ')

if diam == 0:
    st.write('digite um valor maior que zero')
else:
    st.write(f'o preço previsto para uma pizza de {diam} cm é de R$ {model.predict([[diam]])[0]:.2f}')# mostrar o preço previsto para o diâmetro digitado


