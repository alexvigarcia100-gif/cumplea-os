import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.set_page_config(page_title="Invitación de Cumpleaños")

ARCHIVO = "responses.csv"
PASSWORD_ADMIN = "admin123"

st.title("Invitación a  mi Cumpleaños")

# ======================
# FORMULARIO INVITACIÓN
# ======================
st.subheader("Confirma tu asistencia")

col_nombre, col_gif = st.columns([3, 1])

with col_nombre:
    nombre = st.text_input("Ingresa tu nombre completo")

with col_gif:
    st.image("gifs/dancing-cat-cat.gif", width=100)


respuesta = st.radio(
    "¿Aceptas la invitación?",
    ("Acepto", "No acepto")
)

def guardar_respuesta(nombre, respuesta):
    nueva_fila = {
        "Nombre": nombre,
        "Respuesta": respuesta,
        "Fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    if os.path.exists(ARCHIVO):
        df = pd.read_csv(ARCHIVO)
        df = pd.concat([df, pd.DataFrame([nueva_fila])], ignore_index=True)
    else:
        df = pd.DataFrame([nueva_fila])

    df.to_csv(ARCHIVO, index=False)

if st.button("Enviar respuesta"):
    if nombre.strip() == "":
        st.warning("Por favor ingresa tu nombre")
    else:
        guardar_respuesta(nombre, respuesta)
        st.success("Respuesta registrada correctamente")

st.divider()

# ======================
# PANEL ADMINISTRADOR
# ======================
st.subheader("Panel del organizador")

password = st.text_input(
    "Ingresa la contraseña",
    type="password"
)

if password == PASSWORD_ADMIN:
    st.success("Acceso concedido")

    if os.path.exists(ARCHIVO):
        df = pd.read_csv(ARCHIVO)

        st.write("Respuestas registradas:")
        st.dataframe(df)

        with open(ARCHIVO, "rb") as file:
            st.download_button(
                label="Descargar respuestas (CSV)",
                data=file,
                file_name="responses.csv",
                mime="text/csv"
            )
    else:
        st.info("Aún no hay respuestas registradas")

elif password != "":
    st.error("Contraseña incorrecta")
