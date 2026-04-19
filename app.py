import streamlit as st
import requests
import pandas as pd

# --- CONFIGURACIÓN ---
TOKEN = "6pgKWAUjOrtjtOMFG4MbZJUoz6J11xxa"


URL_BASE = "https://api.baserow.io/"
TABLE_IDS = {
    "estudiante": "7033094",  # Debes poner el ID individual de cada tabla
    "Horarios": "7034459",
    "materia": "7034927",
    "bloque": "8138989",
    "profesores": "8139081",
    "usuario": "8139166"
}

headers = {"Authorization": f"Token {TOKEN}"}
table_name = "estudiante"
# --- FUNCIÓN DE PRUEBA ---
def probar_conexion(table_name):
    table_id = TABLE_IDS[table_name]
    # Agregamos ?user_field_names=true para usar los nombres de columnas que tú pusiste
    url = f"{URL_BASE}{table_id}/?user_field_names=true"
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.json()['results']
        else:
            st.error(f"Error {response.status_code}: {response.text}")
            return None
    except Exception as e:
        st.error(f"Error de conexión: {e}")
        return None
    

# --- FUNCIÓN PARA OBTENER DATOS ---
def get_baserow_data(table_id):
    url = f"{URL_BASE}{table_id}/?user_field_names=true"
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()['results']
    return []

# --- INTERFAZ ---
st.set_page_config(page_title="Horario Telemática", layout="wide")
st.title("📅 Control de Horarios - Unidad Educativa")

menu = ["Inicio", "Ver Horarios", "Gestión Estudiantes", "Materias y Profesores"]
choice = st.sidebar.selectbox("Menú de Navegación", menu)

if choice == "Inicio":
    st.subheader("Bienvenido al Sistema de Gestión de Telemática")
    st.info("Selecciona una opción en el menú lateral para comenzar.")

elif choice == "Ver Horarios":
    st.subheader("🗓️ Cronograma de Clases")
    datos = get_baserow_data(TABLE_IDS["Horarios"])
    if datos:
        df = pd.DataFrame(datos)
        # Limpieza simple de columnas de relación (Baserow devuelve listas)
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("No hay datos registrados en Horarios maria.")

elif choice == "Gestión Estudiantes":
    st.subheader("🎓 Listado de Estudiantes")
    estudiantes = get_baserow_data(TABLE_IDS["estudiante"])
    if estudiantes:
        df_est = pd.DataFrame(estudiantes)
        st.table(df_est[['id', 'Nombre', 'Correo']]) # Ajusta nombres según tus campos
