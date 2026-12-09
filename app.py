
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from scipy import stats

# --------------------------------------------------
# 1. Configuración de la aplicación
# --------------------------------------------------

st.set_page_config(
    page_title="Esperanza de vida en el mundo",
    page_icon="🌍",
    layout="wide"
)

st.title(" Análisis de la esperanza de vida en el mundo")
st.markdown(
    "Exploración de indicadores de salud, educación y desarrollo "
    "en 193 países durante el periodo 2000–2015."
)

# --------------------------------------------------
# 2. Carga de datos
# --------------------------------------------------

@st.cache_data
def cargar_datos():
    datos = pd.read_csv("Life Expectancy Data.csv")
    datos.columns = datos.columns.str.strip()
    return datos

df = cargar_datos()

# --------------------------------------------------
# 3. Filtros interactivos
# --------------------------------------------------

st.sidebar.header("Filtros de consulta")

estatus_disponibles = ["Todos"] + sorted(df["Status"].dropna().unique().tolist())

estatus_seleccionado = st.sidebar.selectbox(
    "Seleccione el estatus de desarrollo:",
    estatus_disponibles
)

anio_min = int(df["Year"].min())
anio_max = int(df["Year"].max())

rango_anios = st.sidebar.slider(
    "Seleccione el periodo:",
    min_value=anio_min,
    max_value=anio_max,
    value=(anio_min, anio_max),
    step=1
)

# Aplicar filtros
df_filtrado = df[
    df["Year"].between(rango_anios[0], rango_anios[1])
].copy()

if estatus_seleccionado != "Todos":
    df_filtrado = df_filtrado[
        df_filtrado["Status"] == estatus_seleccionado
    ]

# Datos válidos para los análisis de esperanza de vida
df_vida = df_filtrado.dropna(subset=["Life expectancy"])

# --------------------------------------------------
# 4. Indicadores principales
# --------------------------------------------------

st.header("1. Resumen general")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Registros filtrados", f"{len(df_filtrado):,}")
col2.metric("Países", f"{df_filtrado['Country'].nunique():,}")

if not df_vida.empty:
    promedio = df_vida["Life expectancy"].mean()
    desviacion = df_vida["Life expectancy"].std()

    col3.metric("Esperanza de vida promedio", f"{promedio:.2f} años")
    col4.metric("Desviación estándar", f"{desviacion:.2f} años")
else:
    col3.metric("Esperanza de vida promedio", "Sin datos")
    col4.metric("Desviación estándar", "Sin datos")

st.caption(
    "Los indicadores se actualizan de acuerdo con los filtros seleccionados. "
    "Los cálculos de esperanza de vida utilizan registros con valores disponibles."
)

# --------------------------------------------------
# 5. Exploración de datos
# --------------------------------------------------

st.header("2. Exploración de los datos")

st.write(
    "La siguiente tabla permite consultar los registros que cumplen "
    "los filtros seleccionados."
)

st.dataframe(
    df_filtrado,
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# 6. Visualizaciones interactivas
# --------------------------------------------------

st.header("3. Visualización de resultados")

if df_vida.empty:
    st.warning("No hay registros disponibles para los filtros seleccionados.")
else:

    # Gráfico 1: Esperanza de vida por estatus
    st.subheader("Esperanza de vida según el nivel de desarrollo")

    resumen_status = (
        df_vida.groupby("Status")["Life expectancy"]
        .mean()
        .reset_index()
    )

    fig_status = px.bar(
        resumen_status,
        x="Status",
        y="Life expectancy",
        color="Status",
        text_auto=".2f",
        labels={
            "Status": "Nivel de desarrollo",
            "Life expectancy": "Esperanza de vida promedio (años)"
        },
        title="Promedio de esperanza de vida por nivel de desarrollo"
    )

    st.plotly_chart(fig_status, use_container_width=True)

    # Gráfico 2: Evolución anual
    st.subheader("Evolución de la esperanza de vida")

    resumen_anual = (
        df_vida.groupby("Year")["Life expectancy"]
        .mean()
        .reset_index()
    )

    fig_anual = px.line(
        resumen_anual,
        x="Year",
        y="Life expectancy",
        markers=True,
        labels={
            "Year": "Año",
            "Life expectancy": "Esperanza de vida promedio (años)"
        },
        title="Evolución del promedio de esperanza de vida"
    )

    st.plotly_chart(fig_anual, use_container_width=True)

    # Gráfico 3: Escolaridad y esperanza de vida
    st.subheader("Escolaridad y esperanza de vida")

    datos_escolaridad = df_vida.dropna(
        subset=["Schooling", "Life expectancy"]
    )

    fig_escolaridad = px.scatter(
        datos_escolaridad,
        x="Schooling",
        y="Life expectancy",
        color="Status",
        hover_name="Country",
        labels={
            "Schooling": "Años de escolaridad",
            "Life expectancy": "Esperanza de vida (años)",
            "Status": "Nivel de desarrollo"
        },
        title="Relación entre escolaridad y esperanza de vida"
    )

    st.plotly_chart(fig_escolaridad, use_container_width=True)

    # Gráfico 4: Mortalidad adulta y esperanza de vida
    st.subheader("Mortalidad adulta y esperanza de vida")

    datos_mortalidad = df_vida.dropna(
        subset=["Adult Mortality", "Life expectancy"]
    )

    fig_mortalidad = px.scatter(
        datos_mortalidad,
        x="Adult Mortality",
        y="Life expectancy",
        color="Status",
        hover_name="Country",
        labels={
            "Adult Mortality": "Mortalidad adulta",
            "Life expectancy": "Esperanza de vida (años)",
            "Status": "Nivel de desarrollo"
        },
        title="Relación entre mortalidad adulta y esperanza de vida"
    )

    st.plotly_chart(fig_mortalidad, use_container_width=True)

    # Gráfico 5: Distribución por estatus
    st.subheader("Distribución de la esperanza de vida")

    fig_box = px.box(
        df_vida,
        x="Status",
        y="Life expectancy",
        color="Status",
        labels={
            "Status": "Nivel de desarrollo",
            "Life expectancy": "Esperanza de vida (años)"
        },
        title="Distribución de la esperanza de vida por nivel de desarrollo"
    )

    st.plotly_chart(fig_box, use_container_width=True)

# --------------------------------------------------
# 7. Validación estadística: prueba t de Welch
# --------------------------------------------------

st.header("4. Validación estadística")

st.write(
    "En la Tarea 3 se aplicó una prueba t de Welch para comparar "
    "el promedio de esperanza de vida entre países desarrollados "
    "y países en desarrollo."
)

grupo_desarrollado = df[
    (df["Status"] == "Developed")
]["Life expectancy"].dropna()

grupo_desarrollo = df[
    (df["Status"] == "Developing")
]["Life expectancy"].dropna()

if len(grupo_desarrollado) > 1 and len(grupo_desarrollo) > 1:

    resultado_t = stats.ttest_ind(
        grupo_desarrollado,
        grupo_desarrollo,
        equal_var=False
    )

    media_desarrollados = grupo_desarrollado.mean()
    media_desarrollo = grupo_desarrollo.mean()
    diferencia = media_desarrollados - media_desarrollo

    col1, col2, col3 = st.columns(3)

    col1.metric("Promedio: desarrollados", f"{media_desarrollados:.2f} años")
    col2.metric("Promedio: en desarrollo", f"{media_desarrollo:.2f} años")
    col3.metric("Diferencia observada", f"{diferencia:.2f} años")

    st.write(f"**Estadístico t:** {resultado_t.statistic:.4f}")
    st.write(f"**Valor p:** {resultado_t.pvalue:.4e}")
    st.write("**Nivel de significancia:** 0,05")

    if resultado_t.pvalue < 0.05:
        st.success(
            "Se encontró evidencia estadística de una diferencia "
            "entre los promedios de ambos grupos."
        )
    else:
        st.info(
            "No se encontró evidencia estadística suficiente para "
            "afirmar que los promedios sean diferentes."
        )

    st.caption(
        "Esta comparación identifica diferencias entre los grupos, "
        "pero no demuestra que el nivel de desarrollo sea la causa "
        "de las diferencias observadas. Además, los registros incluyen "
        "observaciones de los mismos países en distintos años, por lo "
        "que los resultados deben interpretarse con cautela."
    )

# --------------------------------------------------
# 8. Hallazgos y narrativa analítica
# --------------------------------------------------

st.header("5. Hallazgos y narrativa analítica")

st.subheader("¿Qué se analizó?")

st.write("""
Se analizó la esperanza de vida en 193 países durante el periodo
comprendido entre 2000 y 2015, utilizando información relacionada con
la salud, la educación y las condiciones económicas. El conjunto de
datos contiene 2.938 registros y 22 variables. Para el análisis se
consideraron indicadores como el nivel de desarrollo de los países,
la escolaridad, la mortalidad adulta y la presencia de VIH/SIDA.
""")

st.subheader("¿Qué se encontró?")

st.write("""
La esperanza de vida promedio fue de 69,22 años. Al comparar los países
según su nivel de desarrollo, se encontró un promedio de 79,20 años en
los países desarrollados y de 67,11 años en los países en desarrollo.
También se observó un aumento del promedio general, que pasó de 66,75
años en 2000 a 71,62 años en 2015. En el análisis de relaciones, la
escolaridad presentó una asociación positiva con la esperanza de vida,
mientras que la mortalidad adulta presentó una asociación negativa.
""")

st.subheader("¿Qué significan estos resultados?")

st.write("""
Los resultados muestran diferencias importantes en la esperanza de vida
entre los grupos de países y una tendencia general de mejora durante el
periodo estudiado. Las asociaciones encontradas permiten reconocer
indicadores que se comportan conjuntamente con la esperanza de vida,
pero no permiten establecer relaciones de causa y efecto. Por ello,
es importante considerar las condiciones particulares de cada país y
las limitaciones de la información disponible.
""")

st.subheader("¿Qué se recomendaría?")

st.write("""
Se recomienda continuar fortaleciendo el seguimiento de los indicadores
de salud y educación, especialmente en los países en desarrollo.
También resulta conveniente mejorar la disponibilidad y calidad de los
registros, para facilitar comparaciones más completas. Finalmente,
estos resultados pueden servir como punto de partida para realizar
estudios posteriores que profundicen en las diferencias entre países
y en los factores relacionados con la esperanza de vida.
""")

# --------------------------------------------------
# 9. Acerca del análisis
# --------------------------------------------------

st.header("6. Acerca del análisis")

st.write("""
**Fuente de datos:** Life Expectancy Data – Organización Mundial de la Salud
(OMS), disponible en Kaggle.

**Periodo:** 2000–2015.

**Cobertura:** 193 países.

**Metodología:** análisis exploratorio de datos, estadística descriptiva,
análisis de correlación y prueba t de Welch.

**Herramientas:** Python, Pandas, SciPy, Plotly y Streamlit.

Este dashboard presenta los resultados con fines académicos y descriptivos.
Las asociaciones estadísticas no deben interpretarse como evidencia de
causalidad.
""")

st.caption("Tarea 4 Comunicación de Resultados Mediantes Dashboard Interactivo– Especialización en Ciencia de Datos – UNAD")
