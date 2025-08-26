import streamlit as st
from db import get_connection

def crear_cliente():
    st.subheader("👤 Registrar cliente")
    id_cte = st.text_input("ID Cliente")
    nombre = st.text_input("Nombre", max_chars=100)
    ciudad = st.text_input("Ciudad", max_chars=100)
    cp = st.text_input("Código Postal", max_chars=10)
    rfc = st.text_input("RFC", max_chars=20)
    estado = st.text_input("ID Estado")

    if st.button("Guardar"):
        if all([id_cte, nombre, ciudad, cp, rfc, estado]):
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO Clientes (Id_Cte, Id_Estado, Nombre_Cte, Ciudad_Cte, CP_Cte, RFC_Cte)
                VALUES (?, ?, ?, ?, ?, ?)""", id_cte, estado, nombre, ciudad, cp, rfc)
            conn.commit()
            conn.close()
            st.success("Cliente guardado exitosamente.")
        else:
            st.warning("Por favor completa todos los campos.")
