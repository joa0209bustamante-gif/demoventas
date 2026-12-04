import streamlit as st
from servicios import db
from modelos import Producto

st.title("🏪 Sistema de Ventas")

# 1. Mostrar inventario en una tabla interactiva (2 líneas)
st.subheader("📦 Inventario Actual")
productos = db.table("productos").select("*").execute().data
st.dataframe(productos, use_container_width=True)

# 2. Formulario para registrar producto
st.subheader("➕ Nuevo Producto")
with st.form("form_producto"):
    id_p = st.text_input("ID Producto (Ej. P005)")
    nom = st.text_input("Nombre")
    pre = st.number_input("Precio S/", min_value=0.01, step=0.50)
    stk = st.number_input("Stock", min_value=0, step=1)
    guardar = st.form_submit_button("Guardar en Supabase")

    if guardar and id_p and nom:
        nuevo = Producto(id_p, nom, pre, int(stk))
        db.table("productos").insert(nuevo.to_dict()).execute()
        st.success("✅ Producto guardado")
        st.rerun()