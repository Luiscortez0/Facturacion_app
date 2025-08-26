import streamlit as st
from db import get_connection

st.set_page_config(page_title="Factura 2024", layout="wide")
st.title("Sistema de Facturación 2024")

menu = st.sidebar.selectbox("Menú", ["📦 Crear producto", "👤 Crear cliente", "🧾 Generar factura", "📄 Ver facturas"])

if menu == "📦 Crear producto":
    from views.producto import crear_producto
    crear_producto()

elif menu == "👤 Crear cliente":
    from views.cliente import crear_cliente
    crear_cliente()

elif menu == "🧾 Generar factura":
    from views.factura import generar_factura

    generar_factura()

elif menu == "📄 Ver facturas":
    from views.consulta import ver_facturas
    ver_facturas()
    