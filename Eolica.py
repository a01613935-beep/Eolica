import numpy as np
import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

st.write(''' # Predicción de eficiencia energética ''')

st.image("Eolica.jpg", caption="Energía eólica")

st.header('Datos de la turbina')

def user_input_features():

    Velocidad = st.number_input('Velocidad del viento (m/s):', value=10.0)

    Temperatura = st.number_input('Temperatura ambiente (°C):', value=20.0)

    Presion = st.number_input('Presión atmosférica (hPa):', value=1013.0)

    user_input_data = {
        'Velocidad_Viento_ms': Velocidad,
        'Temperatura_Ambiente_C': Temperatura,
        'Presion_Atmosferica_hPa': Presion
    }

    features = pd.DataFrame(user_input_data, index=[0])
    return features

datos = user_input_features()

energia = pd.read_csv('Energia_eolica_final.csv')

X = energia.drop(columns='Eficiencia_Energetica_kWh')
y = energia['Eficiencia_Energetica_kWh']

modelo = LinearRegression()
modelo.fit(X, y)

prediccion = modelo.predict(datos)

st.header('Eficiencia energética esperada')
st.write(round(prediccion[0], 2), 'kWh')
