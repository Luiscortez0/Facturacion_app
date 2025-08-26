import streamlit as st
from db import get_connection
from fpdf import FPDF
import datetime
from decimal import Decimal

def ver_facturas():
    st.subheader("📄 Consulta de facturas")

    conn = get_connection()
    cursor = conn.cursor()

    # Obtener lista de pedidos
    cursor.execute("""
        SELECT p.Id_pedido, p.Id_Cte, c.Nombre_Cte, p.Fecha_pedido
        FROM Cte_Pedido p
        JOIN Clientes c ON c.Id_Cte = p.Id_Cte
        ORDER BY p.Fecha_pedido DESC
    """)
    pedidos = cursor.fetchall()

    if not pedidos:
        st.info("No se encontraron facturas.")
        conn.close()
        return

    id_pedidos = [p[0] for p in pedidos]
    id_seleccionado = st.selectbox("Selecciona un ID de pedido", id_pedidos)

    if id_seleccionado:
        # Obtener datos generales del pedido
        cursor.execute("""
            SELECT p.Id_pedido, p.Fecha_pedido, c.Id_Cte, c.Nombre_Cte, c.RFC_Cte,
                c.Ciudad_Cte, c.CP_Cte, e.Nombre_Estado
            FROM Cte_Pedido p
            JOIN Clientes c ON c.Id_Cte = p.Id_Cte
            JOIN Estado e ON e.Id_Estado = c.Id_Estado
            WHERE p.Id_pedido = ?
        """, (id_seleccionado,))
        factura = cursor.fetchone()

        if factura:
            id_pedido, fecha, id_cte, nombre, rfc, ciudad, cp, estado = factura
            direccion = f"{ciudad}, {estado}, CP {cp}"
            st.markdown("### 🧾 Factura")
            st.write(f"**ID Pedido:** {id_pedido}")
            st.write(f"**Fecha:** {fecha}")
            st.write(f"**Cliente:** {nombre} (ID: {id_cte})")
            st.write(f"**RFC:** {rfc}")
            st.write(f"**Dirección:** {direccion}")

            # Detalles
            cursor.execute("""
                SELECT d.Id_producto, p.Desc_producto, d.Cantidad, p.Precio_unit
                FROM Detalle_Pedido d
                JOIN Productos p ON p.Id_producto = d.Id_producto
                WHERE d.Id_pedido = ?
            """, (id_seleccionado,))
            detalles = cursor.fetchall()

            if detalles:
                st.markdown("### Detalles de productos")
                total = 0
                for prod in detalles:
                    id_prod, desc, cant, precio = prod
                    subtotal = cant * precio
                    total += subtotal
                    st.write(f"- **{desc}** (ID: {id_prod}) — Cantidad: {cant}, Precio: ${precio:.2f}, Subtotal: ${subtotal:.2f}")

                subtotal = total
                iva = subtotal * Decimal("0.16")
                total_def = subtotal + iva

                st.write(f"🧾 **Subtotal:** ${subtotal:.2f}")
                st.write(f"🧾 **IVA (16%):** ${iva:.2f}")
                st.write(f"💵 **Total:** ${total_def:.2f}")

                # Botón para descargar PDF
                if st.button("📥 Descargar factura en PDF"):
                    generar_pdf(id_pedido, fecha, nombre, rfc, direccion, detalles, subtotal, iva, total_def)

            else:
                st.warning("Este pedido no tiene productos.")
        else:
            st.error("Factura no encontrada.")

    conn.close()

def generar_pdf(id_pedido, fecha, nombre, rfc, direccion, detalles, subtotal, iva, total_def):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Factura de Compra", ln=1, align='C')
    pdf.cell(200, 10, txt=f"ID Pedido: {id_pedido}", ln=1)
    pdf.cell(200, 10, txt=f"Fecha: {fecha}", ln=1)
    pdf.cell(200, 10, txt=f"Cliente: {nombre}", ln=1)
    pdf.cell(200, 10, txt=f"RFC: {rfc}", ln=1)
    pdf.cell(200, 10, txt=f"Dirección: {direccion}", ln=1)

    pdf.ln(10)
    pdf.cell(200, 10, txt="Detalles:", ln=1)

    for prod in detalles:
        id_prod, desc, cant, precio = prod
        subtotal = cant * precio
        linea = f"- {desc} (ID {id_prod}) x{cant} @${precio:.2f} = ${subtotal:.2f}"
        pdf.multi_cell(200, 10, txt=linea)

    pdf.ln(5)
    pdf.set_font("Arial", 'B', size=12)
    pdf.cell(200, 10, txt=f"Subtotal: ${subtotal:.2f}", ln=1)
    pdf.cell(200, 10, txt=f"IVA (16%): ${iva:.2f}", ln=1)
    pdf.cell(200, 10, txt=f"Total: ${total_def:.2f}", ln=1)

    nombre_archivo = f"factura_{id_pedido}.pdf"
    pdf.output(nombre_archivo)

    with open(nombre_archivo, "rb") as f:
        st.download_button(
            label="Descargar PDF",
            data=f,
            file_name=nombre_archivo,
            mime="application/pdf"
        )
