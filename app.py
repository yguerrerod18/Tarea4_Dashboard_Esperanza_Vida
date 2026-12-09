

import streamlit as st
import pandas as pd
import plotly.express as px
from scipy import stats
from pathlib import Path

# --------------------------------------------------
# 1. Configuración de la aplicación
# --------------------------------------------------

st.set_page_config(
    page_title="Análisis de esperanza de vida",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Análisis de la esperanza de vida en el mundo")
st.write(
    "Explora la esperanza de vida en diferentes países "
    "entre los años 2000 y 2015."
)

# --------------------------------------------------
# 2. Carga y validación de los datos
# --------------------------------------------------

@st.cache_data
def cargar_datos():
    archivo = Path(__file__).parent / "Life Expectancy Data.csv"

    if not archivo.exists():
        raise FileNotFoundError(
            "No se encontró el archivo Life Expectancy Data.csv."
        )

    datos = pd.read_csv(archivo)
    datos.columns = datos.columns.str.strip()

    columnas_requeridas = [
        "Country",
        "Year",
        "Status",
        "Life expectancy",
        "Schooling",
        "Adult Mortality"
    ]

    faltantes = [
        columna for columna in columnas_requeridas
        if columna not in datos.columns
    ]

    if faltantes:
        raise ValueError(
            f"Faltan columnas necesarias en el archivo: {faltantes}"
        )

    return datos


try:
    df = cargar_datos()
except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
    st.error(f"Error al cargar los datos: {error}")
    st.stop()

# --------------------------------------------------
# 3. Filtros de exploración
# --------------------------------------------------

st.sidebar.header("Filtros de exploración")

estados = ["Todos"] + sorted(df["Status"].dropna().unique().tolist())

estado_seleccionado = st.sidebar.selectbox(
    "Selecciona el tipo de país:",
    estados
)

anio_min = int(df["Year"].min())
anio_max = int(df["Year"].max())

rango_anios = st.sidebar.slider(
    "Selecciona el rango de años:",
    min_value=anio_min,
    max_value=anio_max,
    value=(anio_min, anio_max)
)

df_filtrado = df[
    df["Year"].between(rango_anios[0], rango_anios[1])
].copy()

if estado_seleccionado != "Todos":
    df_filtrado = df_filtrado[
        df_filtrado["Status"] == estado_seleccionado
    ]

df_analisis = df_filtrado.dropna(
    subset=["Life expectancy"]
)

if df_analisis.empty:
    st.warning(
        "No hay registros disponibles para los filtros seleccionados."
    )
    st.stop()

# --------------------------------------------------
# 4. Exploración de datos
# --------------------------------------------------

st.header("1. Exploración de los datos")

st.write(
    "Los siguientes indicadores resumen la información "
    "de acuerdo con los filtros seleccionados."
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Registros", f"{len(df_analisis):,}")
col2.metric(
    "Países",
    f"{df_analisis['Country'].nunique():,}"
)
col3.metric(
    "Esperanza de vida promedio",
    f"{df_analisis['Life expectancy'].mean():.2f} años"
)
col4.metric(
    "Desviación estándar",
    f"{df_analisis['Life expectancy'].std():.2f}"
)

st.subheader("Tabla de datos")
st.dataframe(df_filtrado, width="stretch")

# --------------------------------------------------
# 5. Visualizaciones
# --------------------------------------------------

st.header("2. Visualizaciones")

# Gráfico 1: promedio por tipo de país

st.subheader("Esperanza de vida según el tipo de país")

promedio_estado = (
    df_analisis.groupby("Status")["Life expectancy"]
    .mean()
    .reset_index()
)

fig1 = px.bar(
    promedio_estado,
    x="Status",
    y="Life expectancy",
    color="Status",
    labels={
        "Status": "Tipo de país",
        "Life expectancy": "Esperanza de vida promedio (años)"
    },
    title="Promedio de esperanza de vida por tipo de país"
)

st.plotly_chart(fig1, width="stretch")

# Gráfico 2: evolución anual

st.subheader("Evolución de la esperanza de vida")

promedio_anual = (
    df_analisis.groupby("Year")["Life expectancy"]
    .mean()
    .reset_index()
)

fig2 = px.line(
    promedio_anual,
    x="Year",
    y="Life expectancy",
    markers=True,
    labels={
        "Year": "Año",
        "Life expectancy": "Esperanza de vida promedio (años)"
    },
    title="Evolución anual de la esperanza de vida"
)

st.plotly_chart(fig2, width="stretch")

# Gráfico 3: escolaridad

st.subheader("Escolaridad y esperanza de vida")

datos_escolaridad = df_analisis.dropna(
    subset=["Schooling", "Life expectancy"]
)

fig3 = px.scatter(
    datos_escolaridad,
    x="Schooling",
    y="Life expectancy",
    color="Status",
    hover_name="Country",
    labels={
        "Schooling": "Años de escolaridad",
        "Life expectancy": "Esperanza de vida (años)",
        "Status": "Tipo de país"
    },
    title="Relación entre escolaridad y esperanza de vida"
)

st.plotly_chart(fig3, width="stretch")

# Gráfico 4: mortalidad adulta

st.subheader("Mortalidad adulta y esperanza de vida")

datos_mortalidad = df_analisis.dropna(
    subset=["Adult Mortality", "Life expectancy"]
)

fig4 = px.scatter(
    datos_mortalidad,
    x="Adult Mortality",
    y="Life expectancy",
    color="Status",
    hover_name="Country",
    labels={
        "Adult Mortality": "Mortalidad adulta",
        "Life expectancy": "Esperanza de vida (años)",
        "Status": "Tipo de país"
    },
    title="Relación entre mortalidad adulta y esperanza de vida"
)

st.plotly_chart(fig4, width="stretch")

# Gráfico 5: distribución

st.subheader("Distribución de la esperanza de vida")

fig5 = px.box(
    df_analisis,
    x="Status",
    y="Life expectancy",
    color="Status",
    labels={
        "Status": "Tipo de país",
        "Life expectancy": "Esperanza de vida (años)"
    },
    title="Distribución de la esperanza de vida por tipo de país"
)

st.plotly_chart(fig5, width="stretch")

# --------------------------------------------------
# 6. Prueba estadística
# --------------------------------------------------

st.header("3. Comparación estadística")

st.write(
    "Se utiliza la prueba t de Welch para comparar el promedio "
    "de esperanza de vida entre países desarrollados y en desarrollo."
)

st.info(
    "Esta comparación utiliza todos los registros disponibles "
    "del periodo 2000-2015, independientemente de los filtros seleccionados."
)

datos_prueba = df.dropna(
    subset=["Life expectancy", "Status"]
)

desarrollados = datos_prueba[
    datos_prueba["Status"] == "Developed"
]["Life expectancy"]

en_desarrollo = datos_prueba[
    datos_prueba["Status"] == "Developing"
]["Life expectancy"]

if len(desarrollados) > 1 and len(en_desarrollo) > 1:

    resultado = stats.ttest_ind(
        desarrollados,
        en_desarrollo,
        equal_var=False
    )

    diferencia = desarrollados.mean() - en_desarrollo.mean()

    st.write(
        f"El promedio de esperanza de vida de los países desarrollados "
        f"fue de **{desarrollados.mean():.2f} años**, mientras que "
        f"el de los países en desarrollo fue de "
        f"**{en_desarrollo.mean():.2f} años**."
    )

    st.write(
        f"La diferencia entre los promedios fue de "
        f"**{diferencia:.2f} años**."
    )

    st.write(f"Valor p: **{resultado.pvalue:.4e}**")

    if resultado.pvalue < 0.05:
        st.success(
            "Se encontró una diferencia estadísticamente significativa "
            "entre los promedios de los dos grupos."
        )
    else:
        st.info(
            "No se encontró evidencia estadística suficiente "
            "para afirmar que los promedios son diferentes."
        )

    st.caption(
        "Nota: los datos contienen observaciones repetidas de países "
        "en diferentes años. Esta posible dependencia debe tenerse "
        "en cuenta al interpretar el resultado."
    )

else:
    st.warning(
        "No hay suficientes registros de ambos grupos para realizar "
        "la comparación estadística."
    )

# --------------------------------------------------
# 7. Hallazgos y recomendaciones
# --------------------------------------------------

st.header("4. Hallazgos y recomendaciones")

st.caption(
    "Los siguientes hallazgos corresponden al análisis general "
    "del conjunto de datos y no cambian con los filtros."
)

st.subheader("¿Qué analicé?")

st.write(
    "Se analizó la esperanza de vida de diferentes países entre "
    "2000 y 2015, considerando su clasificación como desarrollados "
    "o en desarrollo y otras variables relacionadas con las "
    "condiciones de vida."
)

st.subheader("¿Qué encontré?")

st.write(
    "Los países desarrollados presentaron un promedio de esperanza "
    "de vida superior al de los países en desarrollo. También se "
    "observó una tendencia general de aumento de la esperanza de "
    "vida durante el periodo estudiado. La escolaridad mostró una "
    "relación positiva con esta variable, mientras que la mortalidad "
    "adulta presentó una relación negativa."
)

st.subheader("¿Qué significa?")

st.write(
    "Los resultados muestran diferencias entre los grupos de países "
    "y asociaciones entre la esperanza de vida y algunas condiciones "
    "sociales y de salud. Sin embargo, estas relaciones no permiten "
    "afirmar que una variable sea la causa directa de otra."
)

st.subheader("¿Qué recomendaría?")

st.write(
    "Se recomienda fortalecer las estrategias relacionadas con la "
    "educación, la prevención de enfermedades y el acceso a servicios "
    "de salud. También sería conveniente realizar análisis adicionales "
    "que permitan estudiar las diferencias entre países y su evolución "
    "a lo largo del tiempo."
)

# --------------------------------------------------
# 8. Acerca del análisis
# --------------------------------------------------

st.header("Acerca del análisis")

st.write(
    "Este dashboard fue desarrollado en Python utilizando Streamlit "
    "y Plotly. Se basa en el conjunto de datos Life Expectancy Data "
    "de la Organización Mundial de la Salud, que contiene información "
    "de diferentes países para el periodo 2000-2015."
)

