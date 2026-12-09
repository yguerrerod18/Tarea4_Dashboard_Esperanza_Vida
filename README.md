
# Dashboard Interactivo: Análisis de la esperanza de vida en el mundo (2000–2015)

**Dashboard publicado en vivo:** [https://tarea4dashboardesperanzavida-e9wd6fuk3etqwm3gbew3ip.streamlit.app/](https://tarea4dashboardesperanzavida-e9wd6fuk3etqwm3gbew3ip.streamlit.app/)

## Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado con Python y Streamlit para analizar la esperanza de vida en 193 países durante el periodo 2000–2015. Se utiliza el conjunto de datos Life Expectancy Data, disponible en Kaggle, que contiene 2.938 registros y 22 variables relacionadas con la salud, la educación y las condiciones económicas de los países.

El análisis permite explorar las diferencias entre países desarrollados y en desarrollo, observar la evolución de la esperanza de vida y examinar su relación con indicadores como la escolaridad y la mortalidad adulta. La aplicación incorpora filtros interactivos, indicadores estadísticos, visualizaciones y una prueba t de Welch para comparar los promedios de ambos grupos. Los resultados se presentan con fines académicos y no establecen relaciones de causalidad.

## Vista Previa del Dashboard

![Captura del Dashboard](captura_dashboard.png)

## Principales hallazgos

1. La esperanza de vida promedio del conjunto de datos fue de 69,22 años.
2. Los países desarrollados registraron un promedio de 79,20 años, frente a 67,11 años en los países en desarrollo.
3. El promedio general aumentó de 66,75 años en 2000 a 71,62 años en 2015.
4. La escolaridad presentó una correlación positiva de 0,75 con la esperanza de vida.
5. La mortalidad adulta presentó una correlación negativa de -0,70 con la esperanza de vida.

## Archivos del proyecto

- `app.py`: código fuente del dashboard.
- `Life Expectancy Data.csv`: conjunto de datos utilizado.
- `requirements.txt`: dependencias necesarias para ejecutar la aplicación.
- `README.md`: documentación del proyecto.

## Instalación y ejecución local

1. Clonar este repositorio:

   ```bash
   git clone https://github.com/yguerrerod18/Tarea4_Dashboard_Esperanza_Vida.git
   cd Tarea4_Dashboard_Esperanza_Vida
   ```
2. Instalar las dependencias requeridas:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecutar la aplicación Streamlit:
   ```bash
   streamlit run app.py
   ```
4. Abrir el navegador en `http://localhost:8501`.

--

* **Estudiante:** Yurani Guerrero Diagama
* **Curso:** Programación para el Análisis de Datos (Código: 203008069) — Grupo 19
* **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
* **Fecha:** Diciembre de 2026
