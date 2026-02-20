import streamlit as st
import sqlparse
from app import respuesta

# 1. Configuración de la página
st.set_page_config(
    page_title="AI SQL generador",
    page_icon="💾",
    layout="wide"
)

# Estilos personalizados para mejorar la visualización
st.markdown("""
    <style>
    .stCodeBlock {
        border: 1px solid #4a4a4a;
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. Encabezado
st.title("🤖 Generador SQL Experto")
st.info("Introduce el esquema de tus tablas y la consulta que necesitas en lenguaje natural.")

# 3. Formulario de entrada
with st.form("sql_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 Esquema DB")
        esquema = st.text_area(
            "Define las tablas:", 
            placeholder="""
Tabla 1: clientes (columnas: id_cliente,nombre,apellidos,email,pais,ciudad,edad,genero)
Tabla 2: transacciones (columnas: id_transaccion,id_cliente,fecha_compra,producto,categoria_producto,precio_unitario,cantidad,importe_total,metodo_pago,coste_envio,coste_fabricacion)
Relación: clientes.id_cliente = transacciones.id_cliente
""",
            height=200
        )
    
    with col2:
        st.subheader("🔍 Consulta LN")
        pregunta = st.text_area(
            "¿Qué quieres saber?", 
            placeholder="Ej: Dame el top 5 clientes por volumen de compra",
            height=200
        )
    
    submit_button = st.form_submit_button("🚀 Generar Código SQL", use_container_width=True)

# 4. Lógica de ejecución y visualización
if submit_button:
    if not esquema or not pregunta:
        st.warning("⚠️ Por favor, rellena ambos campos para continuar.")
    else:
        with st.spinner("Generando consulta optimizada..."):
            # Llamamos a la función de tu app.py
            resultado = respuesta(pregunta, esquema)
            
            if resultado and "sql" in resultado:
                st.divider()
                
                # --- TRATAMIENTO DEL SQL ---
                sql_raw = resultado.get("sql").replace("\\n", "\n")
                
                # Formateo profesional con sqlparse
                sql_formateado = sqlparse.format(
                    sql_raw, 
                    reindent=True, 
                    keyword_case='upper'
                )
                
                # Visualización del Código
                st.subheader("📊 Resultado SQL")
                st.code(sql_formateado, language="sql", line_numbers=True)
                
                # --- TRATAMIENTO DE LA EXPLICACIÓN ---
                st.subheader("📖 Explicación paso a paso")
                explicacion = resultado.get("explicación", "Sin explicación detallada.").replace("\\n", "\n")
                st.markdown(explicacion)
                
                # Botón extra: Copiar al portapapeles (Streamlit ya lo incluye en st.code)
                st.success("✅ ¡Consulta generada con éxito!")
            else:
                st.error("❌ La IA no pudo procesar la solicitud. Intenta ser más específico con el esquema.")

# 5. Pie de página
st.caption("Desarrollado con Streamlit • Groq Llama-3.3 • SQLParse")