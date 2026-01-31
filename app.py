import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Configuración de la página
st.set_page_config(page_title="Predicción de Diabetes - NurseCalc", layout="centered")

# Cargar el modelo y el escalador
model = joblib.load('models/diabetes_model.pkl')
scaler = joblib.load('models/scaler.pkl')

st.title(" Asistente de Diagnóstico de Diabetes")
st.markdown("""
Esta aplicación utiliza un modelo de Machine Learning para estimar la probabilidad de diabetes.
*Desarrollado como herramienta de apoyo para el personal de salud.*
""")

# Crear columnas para el formulario
col1, col2 = st.columns(2)

with col1:
    pregnancies = st.number_input("Número de Embarazos", min_value=0, step=1)
    glucose = st.number_input("Glucosa (mg/dL)", min_value=0)
    blood_pressure = st.number_input("Presión Arterial (mm Hg)", min_value=0)
    insulin = st.number_input("Insulina (mu U/ml)", min_value=0)

with col2:
    bmi = st.number_input("Índice de Masa Corporal (IMC)", min_value=0.0, format="%.1f")
    pedigree = st.number_input("Función de Pedigrí (Herencia)", min_value=0.0, format="%.3f")
    age = st.number_input("Edad (años)", min_value=0, step=1)

# Botón de predicción
if st.button("Realizar Diagnóstico"):
    # 1. Organizar los datos (DEBEN estar en el mismo orden que en el entrenamiento)
    # [Pregnancies, Glucose, BloodPressure, Insulin, BMI, DiabetesPedigreeFunction, Age]
    input_data = np.array([[pregnancies, glucose, blood_pressure, insulin, bmi, pedigree, age]])
    
    # 2. Escalar los datos
    input_scaled = scaler.transform(input_data)
    
    # 3. Predecir
    probabilidad = model.predict_proba(input_scaled)[0][1]
    resultado = "Positivo" if probabilidad > 0.5 else "Negativo"
    
    # 4. Mostrar resultados
    st.divider()
    if resultado == "Positivo":
        st.error(f"### Resultado: {resultado}")
    else:
        st.success(f"### Resultado: {resultado}")
        
    st.metric("Probabilidad de Diabetes", f"{probabilidad:.2%}")
    st.info("Nota: Esta es una simulación basada en datos estadísticos. No reemplaza un diagnóstico médico real.")