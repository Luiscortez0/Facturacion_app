import streamlit as st
from db import get_connection
from datetime import datetime

def generar_factura():
    st.subheader("🧾 Generar factura")

    conn = get_connection()
    cursor = conn.cursor()

    # Obtener clientes
    cursor.execute("SELECT Id_Cte, Nombre_Cte FROM Clientes")
    clientes = cursor.fetchall()
    cliente_map = {f"{c[0]} - {c[1]}": c[0] for c in clientes}
    cliente_sel = st.selectbox("Selecciona cliente", list(cliente_map.keys()))
    cliente_id = cliente_map.get(cliente_sel)

    # Obtener productos
    cursor.execute("SELECT Id_producto, Desc_producto, Precio_unit FROM Productos")
    productos = cursor.fetchall()
    producto_map = {f"{p[0]} - {p[1]}": p[0] for p in productos}
    producto_precios = {p[0]: p[2] for p in productos}

    # Factura temporal (guardada en sesión)
    if "factura" not in st.session_state:
        st.session_state.factura = []

    st.markdown("### ➕ Agregar producto a factura")
    prod_nombre = st.selectbox("Producto", list(producto_map.keys()))
    prod_id = producto_map.get(prod_nombre)
    cant = st.number_input("Cantidad", min_value=1, step=1)

    if st.button("Agregar a factura"):
        if prod_id in producto_precios:
            precio = producto_precios[prod_id]
            st.session_state.factura.append((prod_id, cant, precio))
            st.success("Producto agregado.")
        else:
            st.error(f"⚠️ El producto con ID {prod_id} no se encuentra en el listado de precios.")

    # Mostrar factura acumulada
    if st.session_state.factura:
        st.markdown("### 📝 Detalle de la factura")
        total = 0
        for idx, (pid, cant, precio) in enumerate(st.session_state.factura, 1):
            subtotal = cant * precio
            st.write(f"{idx}. Producto: {pid}, Cantidad: {cant}, Precio: ${precio:.2f}, Subtotal: ${subtotal:.2f}")
            total += subtotal

        st.success(f"Total: ${total:.2f}")

    if st.button("💾 Guardar factura"):
        try:
            # Obtener el último Id_pedido
            cursor.execute("SELECT MAX(Id_pedido) FROM Cte_Pedido")
            ultimo_id = cursor.fetchone()[0]

            if ultimo_id is None:
                nuevo_id_pedido = 1
            else:
                nuevo_id_pedido = int(ultimo_id) + 1

            # Validar que no exista ya ese ID por cualquier error de concurrencia
            cursor.execute("SELECT COUNT(*) FROM Cte_Pedido WHERE Id_pedido = ?", (nuevo_id_pedido,))
            ya_existe = cursor.fetchone()[0]

            if ya_existe:
                st.error("❌ El ID del pedido ya existe. Intenta nuevamente.")
            else:
                # Insertar encabezado
                fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                cursor.execute(
                    "INSERT INTO Cte_Pedido (Id_pedido, Id_Cte, Fecha_pedido) VALUES (?, ?, ?)",
                    (nuevo_id_pedido, cliente_id, fecha_actual)
                )

                # Insertar detalles
                for pid, cant, precio in st.session_state.factura:
                    cursor.execute(
                        "INSERT INTO Detalle_Pedido (Id_pedido, Id_producto, Cantidad) VALUES (?, ?, ?)",
                        (nuevo_id_pedido, pid, cant)
                    )

                conn.commit()
                st.success(f"✅ Factura guardada con ID: {nuevo_id_pedido}")
                st.session_state.factura.clear()
        except Exception as e:
            conn.rollback()
            st.error(f"❌ Error al guardar la factura: {e}")

    else:
        st.info("No hay productos agregados a la factura.")

    conn.close()
