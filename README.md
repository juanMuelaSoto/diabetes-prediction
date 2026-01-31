# Proyecto de Predicción de Diabetes - NurseCalc
### *Ciencia de Datos aplicada al Entorno Clínico*

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B)
![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-F7931E)

##  Contexto y Problema
Este proyecto nace de la necesidad de herramientas de triaje preventivo en el sector salud. Utilizando el **Pima Indians Diabetes Dataset**, hemos desarrollado un modelo de Machine Learning capaz de identificar pacientes con alto riesgo de diabetes basándose en métricas clínicas básicas.

**Mi Perfil:** Como profesional con experiencia en **Enfermería** y formación en **Ciencia de Datos**, este proyecto busca cerrar la brecha entre la estadística avanzada y la práctica clínica real.

---

## Arquitectura del Proyecto
Mantenemos una estructura modular para facilitar el despliegue y la escalabilidad:

```text
diabetes_prediction/
├── data/               
│   └── diabetes.csv         # Raw Data original
├── notebooks/          
│   └── diabetes_prediction.ipynb  # EDA, Limpieza y Modelado
├── models/             
│   ├── diabetes_model.pkl   # Modelo de Regresión Logística entrenado
│   └── scaler.pkl           # Escalador de datos (StandardScaler)
├── app.py                   # Aplicación Web interactiva (Streamlit)
├── requirements.txt         # Dependencias del entorno
└── README.md                # Documentación del proyecto

Instalación y Ejecución
Clonar el repositorio:


git clone [https://github.com/TU_USUARIO/diabetes-prediction.git](https://github.com/TU_USUARIO/diabetes-prediction.git)
cd diabetes_prediction

Instalar dependencias:


pip install -r requirements.txt
Ejecutar la App de Streamlit: Si el comando estándar no abre la app, utiliza el módulo de Python directamente (recomendado para Windows):


python -m streamlit run app.py
🧪 Pipeline del Proyecto
Análisis Exploratorio (EDA): Identificación de valores nulos ocultos (ceros clínicos imposibles) y análisis de outliers.

Limpieza de Datos: Imputación de valores faltantes mediante la mediana agrupada por Outcome para preservar la señal estadística.

Ingeniería de Características: Análisis de Multicolinealidad mediante VIF (Factor de Inflación de la Varianza) para eliminar variables redundantes (como SkinThickness).

Modelado: Entrenamiento de una Regresión Logística optimizada para el Recall, minimizando los Falsos Negativos en un contexto de salud.

Resultados y Visualizaciones
El modelo final demostró una alta capacidad de discriminación:

Métrica Clave: AUC-ROC Score por encima de 0.80.

Variable más influyente: La Glucosa plasmática se confirmó como el predictor clínico más robusto.

Solución de Problemas (Troubleshooting)
Aviso "missing ScriptRunContext": Es un mensaje informativo de la terminal. Si aparece, accede manualmente a http://localhost:8501 en tu navegador.

Error de Módulos: Asegúrate de ejecutar la instalación de requirements.txt dentro de un entorno virtual o con permisos de administrador.

Desarrollado por: [Juan Antonio Muela Soto]

Enfermero & Aspirante a Data Scientist.