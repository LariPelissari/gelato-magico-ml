import streamlit as st
import joblib
import os
import numpy as np

st.set_page_config(page_title='Gelato Mágico - Previsão', layout='centered')
st.title('🍦 Gelato Mágico — Previsão de Vendas de Sorvete')
st.write('Insira a temperatura para prever o número de sorvetes vendidos (modelo simples).')

model_path = os.path.join(os.path.dirname(__file__), 'modelo_vendas.pkl')
model_path = os.path.normpath(model_path)

if not os.path.exists(model_path):
    st.warning('Modelo não encontrado. Rode `python src/train_model.py` para treinar e gerar o arquivo modelo_vendas.pkl.')
else:
    modelo = joblib.load(model_path)
    temp = st.slider('Temperatura (°C)', min_value=15, max_value=45, value=30)
    pred = modelo.predict(np.array([[temp]]))[0]
    st.metric(label='Vendas estimadas', value=f'{pred:.0f} sorvetes')
    st.write('Exemplo de uso rápido — para produção real, considere adicionar tratamento de exceções e validação.')
