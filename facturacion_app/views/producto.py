import streamlit as st
from db import get_connection

def crear_producto():
    st.subheader("🆕 Nuevo producto")
    id_prod = st.text_input("ID del producto")
    desc = st.text_input("Descripción", max_chars=150)
    precio = st.number_input("Precio unitario", min_value=0.0)

    if st.button("Guardar"):
        if id_prod and desc and precio > 0:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO Productos (Id_producto, Desc_producto, Precio_unit) VALUES (?, ?, ?)",
                           id_prod, desc, precio)
            conn.commit()
            conn.close()
            st.success("Producto guardado exitosamente.")
        else:
            st.warning("Completa todos los campos.")
