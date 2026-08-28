import streamlit as st
import pandas as pd


# Configuración general de la página
st.set_page_config(
    page_title="Gestión de Docentes",
    page_icon="📂",
    layout="wide"
)


# Títulos
st.title("📂 Recursos de Gestión del Docente")
st.subheader(
    "Docentes de Asignaturas Generales Ciencias"
)


# Nombre del archivo Excel
NOMBRE_ARCHIVO = "Docentes.xlsx"


# Función para leer el Excel
@st.cache_data
def cargar_datos():
    return pd.read_excel(
        NOMBRE_ARCHIVO,
        dtype={"NRC": str}
    )


try:
    # Cargar información
    df = cargar_datos()

    # Limpiar nombres de columnas
    df.columns = df.columns.str.strip()

    # Limpiar NRC y cursos
    df["NRC"] = df["NRC"].fillna("").str.strip()
    df["CURSO"] = df["CURSO"].fillna("").str.strip()

    # Obtener cursos únicos
    lista_cursos = sorted(
        df.loc[df["CURSO"] != "", "CURSO"]
        .unique()
        .tolist()
    )

    # Selector
    curso_seleccionado = st.selectbox(
        "🎓 Seleccione curso:",
        lista_cursos
    )

    if curso_seleccionado:
        # Filtrar el curso seleccionado
        df_filtrado = df[
            df["CURSO"] == curso_seleccionado
        ].copy()

        st.divider()

        # Encabezado y total
        col1, col2 = st.columns([3, 1])

        with col1:
            st.subheader("👨‍🏫 Lista de Docentes")

        with col2:
            st.metric(
                "Total de registros",
                len(df_filtrado)
            )

        # Columnas que se mostrarán
        columnas_resultado = [
            "CAMPUS",
            "NRC",
            "COD_ASIGNATURA",
            "CURSO",
            "DOCENTE"
        ]

        # Preparar descarga
        csv = df_filtrado[columnas_resultado].to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            label="📥 Descargar lista filtrada (CSV)",
            data=csv,
            file_name=f"Docentes_{curso_seleccionado}.csv",
            mime="text/csv"
        )

        # Mostrar tabla
        st.dataframe(
            df_filtrado[columnas_resultado],
            use_container_width=True,
            hide_index=True
        )

except FileNotFoundError:
    st.error(
        f"No se encontró el archivo {NOMBRE_ARCHIVO}."
    )

except KeyError as error:
    st.error(
        f"Falta una columna obligatoria en el Excel: {error}"
    )

except Exception as error:
    st.error(
        f"Error al leer el archivo Excel: {error}"
    )
