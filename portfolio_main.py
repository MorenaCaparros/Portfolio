#!/usr/bin/env python3
"""
Portfolio Personal - Morena Caparrós
Analista de Datos | BI & Automatización | Procesos + Big Data
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Importar configuración de estilos
from style_config import get_custom_css, COLOR_PALETTE, get_plotly_theme

# Configurar página
st.set_page_config(
    page_title="Morena Caparrós - Portfolio",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Aplicar CSS personalizado
st.markdown(get_custom_css(), unsafe_allow_html=True)

# Configuración de páginas
PAGES = {
    "Quién Soy": "quien_soy",
    "Chat with your Data": "chat_data",
    "Visualizaciones": "dashboards",
    "Procesos y Automatización": "automatizacion"
}

def main():
    """Función principal del portfolio"""

    # Sidebar para navegación
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; margin-bottom: 2rem;">
            <h2 style="color: #B3FF00; margin-bottom: 0.5rem;">Morena Caparrós</h2>
            <p style="color: #A1A1AA; font-size: 0.9rem;">Analista de Datos | BI & Automatización</p>
        </div>
        """, unsafe_allow_html=True)

        # Inicializar página seleccionada
        if 'selected_page' not in st.session_state:
            st.session_state.selected_page = "Quién Soy"

        # Navegación con botones
        st.markdown("### Navegación")

        for page_name in PAGES.keys():
            # Determinar si esta página está activa
            is_active = st.session_state.selected_page == page_name

            # Crear el botón
            if st.button(
                page_name,
                key=f"nav_{page_name}",
                use_container_width=True,
                type="primary" if is_active else "secondary"
            ):
                if not is_active:  # Solo cambiar si no está ya activo
                    st.session_state.selected_page = page_name
                    st.rerun()

        st.markdown("---")

        # Links rápidos
        st.markdown("""
        <div style="margin-top: 1rem;">
            <h4 style="color: #00F5D4; margin-bottom: 1rem;">Conecta Conmigo</h4>
        </div>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            if st.button("CV"):
                st.info("Descarga disponible próximamente")
        with col2:
            if st.button("LinkedIn"):
                st.info("Link próximamente")

    # Contenido principal según página seleccionada
    page_function = PAGES[st.session_state.selected_page]

    if page_function == "quien_soy":
        render_quien_soy()
    elif page_function == "chat_data":
        render_chat_data()
    elif page_function == "dashboards":
        render_dashboards()
    elif page_function == "automatizacion":
        render_automatizacion()

def render_quien_soy():
    """Renderizar página Quién Soy"""

    # Header principal
    st.markdown("""
    <div style="text-align: center; margin-bottom: 3rem;">
        <h1 style="font-size: 3.5rem; margin-bottom: 1rem;">Morena Caparrós</h1>
        <h2 style="color: #00F5D4; font-size: 1.8rem; margin-bottom: 2rem;">
            Analista de Datos | BI & Automatización | Procesos + Big Data
        </h2>
    </div>
    """, unsafe_allow_html=True)

    # Layout principal
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""
        ### Sobre Mí

        Soy analista de datos con experiencia en **automatización de procesos**, **visualización interactiva** y **business intelligence**. Me apasiona transformar datos en insights accionables y diseñar soluciones que hagan más simples y eficientes las decisiones en equipos y organizaciones.

        Combino formación en **Ciencia de Datos** y **Abogacía** con experiencia práctica en ETL, análisis de métricas y desarrollo de dashboards en distintos contextos (educativos, tecnológicos y e-commerce).
        """)

        # Links internos integrados
        st.markdown(f"""
        <div style="background: rgba(30, 30, 46, 0.6); padding: 1.5rem; border-radius: 12px; border: 1px solid #9D4EDD; margin: 1.5rem 0;">
            <h4 style="color: #9D4EDD; margin-bottom: 1rem;">Explora Mi Trabajo</h4>
            <p style="margin-bottom: 0.5rem;">
                Cuando hablo de <strong>IA Generativa</strong> → <em>Ve a la sección "Chat with your Data"</em>
            </p>
            <p style="margin-bottom: 0.5rem;">
                Cuando menciono <strong>Visualizaciones</strong> → <em>Explora mis "Dashboards"</em>
            </p>
            <p style="margin-bottom: 0;">
                Cuando hablo de <strong>ETL y Automatización</strong> → <em>Descubre mis "Procesos"</em>
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        # Avatar placeholder
        st.markdown("""
        <div style="text-align: center; background: linear-gradient(135deg, rgba(179, 255, 0, 0.1), rgba(0, 245, 212, 0.1));
                    border: 2px solid #B3FF00; border-radius: 20px; padding: 2rem; margin-bottom: 2rem;">
            <div style="width: 150px; height: 150px; background: linear-gradient(135deg, #B3FF00, #00F5D4);
                        border-radius: 50%; margin: 0 auto 1rem auto; display: flex; align-items: center; justify-content: center;">
                <span style="font-size: 4rem;">[ICON]</span>
            </div>
            <h4 style="color: #B3FF00; margin-bottom: 0.5rem;">Data Explorer</h4>
            <p style="color: #A1A1AA; font-size: 0.9rem;">Transformando datos en decisiones</p>
        </div>
        """, unsafe_allow_html=True)

        # CTA Buttons
        if st.button("Ver Mis Dashboards", key="cta_dashboards"):
            st.session_state.selected_page = "Visualizaciones"
            st.rerun()

        if st.button("Demo IA + Datos", key="cta_demo"):
            st.session_state.selected_page = "Chat with your Data"
            st.rerun()

    # Secciones de habilidades
    st.markdown("---")

    # Habilidades técnicas
    st.markdown("### Habilidades Técnicas")

    tech_col1, tech_col2 = st.columns(2)

    with tech_col1:
        st.markdown("""
        **Lenguajes y Bases de Datos:**
        - Python, SQL, JavaScript, TypeScript
        - HTML & CSS

        **Big Data & Cloud:**
        - PySpark, Microsoft Fabric
        - Lakehouse, Dataflows, ETL en capas

        **Visualización y BI:**
        - Power BI, Looker Studio, Tableau
        - Excel intermedio
        """)

    with tech_col2:
        st.markdown("""
        **ETL & Automatización:**
        - Google Sheets avanzado
        - Google Apps Script
        - Integraciones cloud

        **Análisis Web:**
        - Google Analytics

        **Herramientas de Desarrollo:**
        - Git, Streamlit, Plotly
        """)

    # Habilidades en desarrollo
    st.markdown("### Habilidades en Desarrollo")

    dev_col1, dev_col2 = st.columns(2)

    with dev_col1:
        st.markdown("""
        **IA Generativa:**
        - OpenAI, Gemini, Claude, Groq
        - Modelos pre-entrenados en cloud

        **Conversational BI:**
        - Asistentes que consultan BD en lenguaje natural
        - Dashboards dinámicos generados por IA
        """)

    with dev_col2:
        st.markdown("""
        **Frameworks de IA para datos:**
        - LangChain, LlamaIndex
        - Integraciones con Streamlit

        **Modelos Open Source:**
        - Llama-3, Mixtral, Gemma
        """)

def render_chat_data():
    """Renderizar página Chat with your Data"""

    st.markdown("""
    <div style="text-align: center; margin-bottom: 3rem;">
        <h1>Chat with your Data</h1>
        <h3 style="color: #00F5D4;">Conversational BI en Acción</h3>
    </div>
    """, unsafe_allow_html=True)

    # Check if user clicked to switch to interactive mode
    if getattr(st.session_state, 'switch_to_interactive', False):
        default_demo = 1  # Index for "Demo Interactiva en Vivo"
        # Clear the flag
        st.session_state.switch_to_interactive = False
    else:
        default_demo = 0  # Index for "Información del Proyecto"

    # Opciones de demo
    demo_option = st.radio(
        "Selecciona el tipo de demo:",
        ["Información del Proyecto", "Demo Interactiva en Vivo"],
        index=default_demo,
        key="demo_mode"
    )

    if demo_option == "Información del Proyecto":
        # Descripción del proyecto
        st.markdown("""
        ### ¿Qué es esto?

        Este demo muestra cómo un usuario puede hacer **consultas en lenguaje natural** a una base de tickets de soporte,
        y la IA responde con **tablas y dashboards** automáticamente generados.

        **Flujo del proceso:**
        1. Usuario: *"¿Cuántos tickets tuvimos en enero?"*
        2. IA: Convierte la pregunta en código Python/Pandas
        3. Sistema: Ejecuta el análisis y muestra resultados visuales
        4. Usuario: Obtiene insights inmediatos
        """)

        # Botón para cambiar a demo en vivo
        if st.button("¡Probar Demo Interactiva!", key="switch_to_demo", type="primary"):
            # Use a different session state key to trigger the change
            st.session_state.switch_to_interactive = True
            st.rerun()

        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown("""
            <div style="background: rgba(179, 255, 0, 0.1); padding: 2rem; border-radius: 15px; border: 2px solid #B3FF00;">
                <h4 style="color: #B3FF00;">Funcionalidades Incluidas</h4>
                <ul style="color: #A1A1AA; font-size: 0.95rem;">
                    <li><strong>Consultas en lenguaje natural</strong> - Pregunta como hablas normalmente</li>
                    <li><strong>Generación automática de gráficos</strong> - Plotly dinámico</li>
                    <li><strong>Análisis de satisfacción del cliente</strong> - Métricas clave</li>
                    <li><strong>Dashboards dinámicos</strong> - Visualizaciones inteligentes</li>
                    <li><strong>Historial de consultas</strong> - Reutiliza análisis anteriores</li>
                    <li><strong>Dual AI Provider</strong> - OpenAI + Groq (Llama-3)</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            **Tecnologías Utilizadas:**
            - **Streamlit** (Frontend)
            - **OpenAI GPT-3.5** (NLP)
            - **Groq + Llama-3** (Alternativa rápida)
            - **Pandas** (Análisis de datos)
            - **Plotly** (Visualizaciones)
            - **Python** (Backend)
            """)

    elif demo_option == "Demo Interactiva en Vivo":
        # Aquí incluimos el demo real
        render_tickets_demo()

def render_tickets_demo():
    """Renderizar el demo real de tickets integrado"""

    st.markdown("""
    <div style="background: rgba(0, 245, 212, 0.1); padding: 1.5rem; border-radius: 12px; border: 2px solid #00F5D4; margin-bottom: 2rem;">
        <h3 style="color: #00F5D4; margin-bottom: 1rem;">Demo Interactiva - Chat con Tickets de Soporte</h3>
        <p style="color: #EAEAEA; margin-bottom: 0.5rem;">
            Esta es la aplicación real funcionando. Puedes hacer preguntas en español sobre los datos de tickets.
        </p>
        <p style="color: #A1A1AA; font-size: 0.9rem;">
            <strong>Tip:</strong> Prueba preguntas como "¿cuántos tickets hay por mes?" o "muestra la satisfacción promedio"
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Importar y ejecutar la lógica del demo real
    try:
        # Cargar datos
        @st.cache_data
        def load_tickets_data():
            """Load the support tickets dataset"""
            df = pd.read_csv('tickets_soporte.csv')
            df['fecha'] = pd.to_datetime(df['fecha'])
            df['mes'] = df['fecha'].dt.to_period('M')
            df['año'] = df['fecha'].dt.year
            return df

        df = load_tickets_data()

        # Mostrar estadísticas rápidas
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Tickets", len(df))
        with col2:
            st.metric("Satisfacción Promedio", f"{df['satisfaccion'].mean():.1f}/5")
        with col3:
            st.metric("Tiempo Promedio", f"{df['tiempo_resolucion_horas'].mean():.1f}h")
        with col4:
            st.metric("Tipos de Consulta", df['tipo'].nunique())

        st.markdown("---")

        # Sección de consulta IA
        st.markdown("### Haz tu Consulta en Lenguaje Natural")

        # Inicializar variable de consulta seleccionada
        if 'selected_query' not in st.session_state:
            st.session_state.selected_query = ""

        # Botones de ejemplos rápidos
        st.markdown("**Consultas de Ejemplo:**")
        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("Tickets por mes", key="query1"):
                st.session_state.selected_query = "¿Cuántos tickets hay por mes?"
        with col2:
            if st.button("Satisfacción promedio", key="query2"):
                st.session_state.selected_query = "¿Cuál es la satisfacción promedio?"
        with col3:
            if st.button("Tipos más comunes", key="query3"):
                st.session_state.selected_query = "¿Cuáles son los tipos de tickets más comunes?"

        # Input para consulta
        user_query = st.text_input(
            "Escribe tu pregunta sobre los datos:",
            value=st.session_state.selected_query,
            placeholder="Ej: ¿Cuántos tickets se resolvieron en enero de 2024?",
            key="user_query_demo"
        )

        # Procesar consulta si existe
        if user_query:
            with st.spinner("Analizando tu consulta..."):
                # Simulación de respuesta de IA (aquí iría la lógica real de tu app.py)
                st.markdown(f"""
                <div style="background: rgba(157, 78, 221, 0.1); padding: 1.5rem; border-radius: 12px; border: 1px solid #9D4EDD; margin: 1rem 0;">
                    <h5 style="color: #9D4EDD;">Respuesta de IA:</h5>
                    <p style="color: #EAEAEA;">"Analizando: <em>{user_query}</em>"</p>
                </div>
                """, unsafe_allow_html=True)

                # Generar respuesta basada en la consulta
                if "mes" in user_query.lower() or "month" in user_query.lower():
                    # Gráfico por mes
                    monthly_data = df.groupby(df['fecha'].dt.to_period('M')).size().reset_index()
                    monthly_data.columns = ['Mes', 'Cantidad']
                    monthly_data['Mes'] = monthly_data['Mes'].astype(str)

                    fig = px.bar(monthly_data, x='Mes', y='Cantidad',
                               title='Tickets por Mes',
                               color='Cantidad',
                               color_continuous_scale=['#9D4EDD', '#00F5D4', '#B3FF00'])
                    fig.update_layout(**get_plotly_theme()['layout'])
                    st.plotly_chart(fig, use_container_width=True)

                elif "satisfacción" in user_query.lower() or "satisfaction" in user_query.lower():
                    # Análisis de satisfacción
                    satisfaction_dist = df['satisfaccion'].value_counts().sort_index()

                    fig = px.pie(values=satisfaction_dist.values,
                               names=[f"{i} estrellas" for i in satisfaction_dist.index],
                               title='Distribución de Satisfacción',
                               color_discrete_sequence=['#FF6F3C', '#9D4EDD', '#00F5D4', '#B3FF00', '#00FFFF'])
                    fig.update_layout(**get_plotly_theme()['layout'])
                    st.plotly_chart(fig, use_container_width=True)

                elif "tipo" in user_query.lower() or "type" in user_query.lower():
                    # Análisis por tipo
                    type_data = df['tipo'].value_counts()

                    fig = px.bar(x=type_data.index, y=type_data.values,
                               title='Tickets por Tipo',
                               labels={'x': 'Tipo de Consulta', 'y': 'Cantidad'},
                               color=type_data.values,
                               color_continuous_scale=['#9D4EDD', '#00F5D4', '#B3FF00'])
                    fig.update_layout(**get_plotly_theme()['layout'])
                    st.plotly_chart(fig, use_container_width=True)

                else:
                    # Respuesta general con tabla
                    st.markdown("**Datos Generales:**")
                    st.dataframe(df.head(10), use_container_width=True)

        # Información sobre funcionalidad completa
        with st.expander("Sobre esta Demo"):
            st.markdown("""
            **Nota de Desarrollo:**

            Esta es una versión simplificada del demo integrada en el portfolio.
            La **aplicación completa** incluye:

            **Procesamiento real de IA** con OpenAI y Groq
            **Generación automática de código** Pandas
            **Manejo de errores** inteligente
            **Historial de consultas** persistente
            **Dashboards dinámicos** complejos
            **Manual de usuario** interactivo

            **Para ver la funcionalidad completa**, ejecuta `streamlit run app.py` por separado.
            """)

    except Exception as e:
        st.error(f"Error cargando el demo: {e}")
        st.info("Asegúrate de que el archivo 'tickets_soporte.csv' esté en el directorio del proyecto.")

def render_marketing_dashboard_preview():
    """Render Marketing Digital dashboard preview"""
    st.markdown("""
    ### 📊 Marketing Digital Dashboard
    **Análisis de campañas publicitarias, conversiones y ROI**
    """)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""
        <div style="background: rgba(179, 255, 0, 0.1); padding: 1.5rem; border-radius: 12px; border: 2px solid #B3FF00;">
            <h4 style="color: #B3FF00; margin-bottom: 1rem;">🎯 Funcionalidades Principales</h4>
            <ul style="color: #EAEAEA; line-height: 1.8;">
                <li><strong>KPIs de Performance:</strong> Clics, Impresiones, Conversiones, ROI</li>
                <li><strong>Análisis por Canal:</strong> Google Ads, Meta, LinkedIn</li>
                <li><strong>Evolución Temporal:</strong> Tendencias de conversiones por mes</li>
                <li><strong>Costo por Adquisición:</strong> CPA optimizado por canal</li>
                <li><strong>CTR y Conversion Rate:</strong> Métricas de eficiencia</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        # Demo chart
        import plotly.express as px
        demo_data = pd.DataFrame({
            'Canal': ['Google Ads', 'Meta', 'LinkedIn'],
            'Conversiones': [450, 320, 180],
            'CPA': [8.5, 9.2, 12.1]
        })

        fig = px.bar(demo_data, x='Canal', y='Conversiones',
                    title='Conversiones por Canal (Demo)',
                    color='Conversiones',
                    color_continuous_scale=['#00F5D4', '#B3FF00'])
        fig.update_layout(**get_plotly_theme()['layout'], height=300)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("""
        **📈 Dataset Incluye:**
        - 6 meses de datos
        - 3 canales principales
        - Métricas de rendimiento
        - KPIs calculados

        **🔧 Tecnologías:**
        - Streamlit + Plotly
        - Pandas para análisis
        - Filtros interactivos
        """)

        if st.button("🚀 Abrir Dashboard Marketing", key="open_marketing", type="primary"):
            st.info("💡 Ejecuta: `streamlit run visualizaciones/apps/marketing_app.py`")

        if st.button("⬇️ Descargar Marketing.pbix"):
            st.info("📂 Archivo Power BI disponible próximamente")

def render_rrhh_dashboard_preview():
    """Render People Analytics dashboard preview"""
    st.markdown("""
    ### 👥 People Analytics Dashboard
    **Análisis de RRHH: rotación, ausencias, capacitación y satisfacción**
    """)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""
        <div style="background: rgba(157, 78, 221, 0.1); padding: 1.5rem; border-radius: 12px; border: 2px solid #9D4EDD;">
            <h4 style="color: #9D4EDD; margin-bottom: 1rem;">👥 Análisis People Analytics</h4>
            <ul style="color: #EAEAEA; line-height: 1.8;">
                <li><strong>Rotación de Personal:</strong> Análisis por departamento</li>
                <li><strong>Ausencias y Tendencias:</strong> Tracking mensual</li>
                <li><strong>Capacitaciones:</strong> Completadas por empleado/área</li>
                <li><strong>Satisfacción Laboral:</strong> Ratings y correlaciones</li>
                <li><strong>Insights Automatizados:</strong> Recomendaciones de RRHH</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        # Demo chart
        demo_rrhh = pd.DataFrame({
            'Departamento': ['IT', 'Marketing', 'Ventas', 'RRHH'],
            'Satisfacción': [4.2, 4.5, 3.8, 4.6],
            'Rotación %': [5.2, 3.1, 8.7, 2.1]
        })

        fig = px.scatter(demo_rrhh, x='Rotación %', y='Satisfacción',
                        size=[20, 15, 25, 8], color='Departamento',
                        title='Satisfacción vs Rotación por Depto (Demo)',
                        color_discrete_sequence=COLOR_PALETTE['chart_colors'])
        fig.update_layout(**get_plotly_theme()['layout'], height=300)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("""
        **📊 Métricas Clave:**
        - Empleados activos
        - Tasa de retención
        - Ausencias promedio
        - % Empleados capacitados

        **🎯 Insights:**
        - Correlación capacitación-satisfacción
        - Tendencias de rotación
        - Performance por área
        """)

        if st.button("🚀 Abrir Dashboard RRHH", key="open_rrhh", type="primary"):
            st.info("💡 Ejecuta: `streamlit run visualizaciones/apps/rrhh_app.py`")

        if st.button("⬇️ Descargar RRHH.pbix"):
            st.info("📂 Archivo Power BI disponible próximamente")

def render_support_dashboard_preview():
    """Render Customer Support dashboard preview"""
    st.markdown("""
    ### 🎧 Customer Support Dashboard
    **Análisis de tickets, SLA, satisfacción y performance**
    """)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""
        <div style="background: rgba(0, 245, 212, 0.1); padding: 1.5rem; border-radius: 12px; border: 2px solid #00F5D4;">
            <h4 style="color: #00F5D4; margin-bottom: 1rem;">🎧 Customer Support Analytics</h4>
            <ul style="color: #EAEAEA; line-height: 1.8;">
                <li><strong>Gestión de Tickets:</strong> Volumen, tipos y canales</li>
                <li><strong>SLA Tracking:</strong> Cumplimiento de objetivos de tiempo</li>
                <li><strong>Satisfacción del Cliente:</strong> Ratings y distribución</li>
                <li><strong>Performance por Canal:</strong> Email, Chat, Teléfono</li>
                <li><strong>Análisis Temporal:</strong> Tendencias y patrones</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        # Demo chart
        demo_support = pd.DataFrame({
            'Tipo': ['Técnico', 'Facturación', 'Acceso', 'General'],
            'Tiempo Promedio': [6.2, 4.1, 2.8, 5.5],
            'Satisfacción': [3.8, 4.2, 4.6, 4.0]
        })

        fig = px.bar(demo_support, x='Tipo', y='Tiempo Promedio',
                    title='Tiempo de Resolución por Tipo (Demo)',
                    color='Tiempo Promedio',
                    color_continuous_scale=['#00F5D4', '#9D4EDD', '#FF6F3C'])
        fig.update_layout(**get_plotly_theme()['layout'], height=300)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("""
        **⏱️ SLA Management:**
        - Objetivo: ≤8h resolución
        - Tracking en tiempo real
        - Alertas automáticas

        **📞 Multi-Canal:**
        - Email, Chat, Teléfono
        - Distribución de carga
        - Performance comparison
        """)

        if st.button("🚀 Abrir Dashboard Support", key="open_support", type="primary"):
            st.info("💡 Ejecuta: `streamlit run visualizaciones/apps/customer_support_app.py`")

        if st.button("⬇️ Descargar Support.pbix"):
            st.info("📂 Archivo Power BI disponible próximamente")

def render_dashboards():
    """Renderizar página de Visualizaciones"""

    st.markdown("""
    <div style="text-align: center; margin-bottom: 3rem;">
        <h1>📊 Visualizaciones</h1>
        <h3 style="color: #00F5D4;">Galería de Dashboards Interactivos</h3>
        <p style="color: #A1A1AA;">Business Intelligence aplicado a casos reales</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    ### 🎯 Dashboards Especializados

    Esta sección presenta **3 dashboards completos** desarrollados con datos ficticios pero realistas,
    mostrando capacidades de **análisis**, **visualización** y **storytelling** con datos.
    """)

    # Tabs para las 3 aplicaciones especializadas
    tab1, tab2, tab3 = st.tabs(["📊 Marketing Digital", "👥 People Analytics", "🎧 Customer Support"])

    with tab1:
        render_marketing_dashboard_preview()

    with tab2:
        render_rrhh_dashboard_preview()

    with tab3:
        render_support_dashboard_preview()

    # Additional info section
    st.markdown("---")
    st.markdown("### 🛠️ Tecnologías y Metodología")

    tech_col1, tech_col2, tech_col3 = st.columns(3)

    with tech_col1:
        st.markdown("""
        <div style="background: rgba(30, 30, 46, 0.8); padding: 1.5rem; border-radius: 12px; border: 1px solid #B3FF00;">
            <h5 style="color: #B3FF00;">🔧 Stack Técnico</h5>
            <ul style="color: #A1A1AA; font-size: 0.9rem;">
                <li>Python + Streamlit</li>
                <li>Plotly para visualización</li>
                <li>Pandas para análisis</li>
                <li>CSS personalizado</li>
                <li>Diseño responsive</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with tech_col2:
        st.markdown("""
        <div style="background: rgba(30, 30, 46, 0.8); padding: 1.5rem; border-radius: 12px; border: 1px solid #00F5D4;">
            <h5 style="color: #00F5D4;">📊 Características BI</h5>
            <ul style="color: #A1A1AA; font-size: 0.9rem;">
                <li>KPIs automatizados</li>
                <li>Filtros interactivos</li>
                <li>Insights automáticos</li>
                <li>Exportación a Power BI</li>
                <li>Responsivo para móvil</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with tech_col3:
        st.markdown("""
        <div style="background: rgba(30, 30, 46, 0.8); padding: 1.5rem; border-radius: 12px; border: 1px solid #9D4EDD;">
            <h5 style="color: #9D4EDD;">🎯 Casos de Uso</h5>
            <ul style="color: #A1A1AA; font-size: 0.9rem;">
                <li>Reportes ejecutivos</li>
                <li>Monitoreo operacional</li>
                <li>Análisis de tendencias</li>
                <li>Detección de anomalías</li>
                <li>Toma de decisiones</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # Instructions
    st.markdown("### 🚀 Cómo Ejecutar los Dashboards")

    st.markdown("""
    <div style="background: rgba(30, 30, 46, 0.6); padding: 1.5rem; border-radius: 12px; border: 1px solid #FF6F3C;">
        <h5 style="color: #FF6F3C; margin-bottom: 1rem;">💻 Instrucciones de Ejecución</h5>
        <div style="background: #1a1a1a; padding: 1rem; border-radius: 8px; margin: 1rem 0;">
            <code style="color: #B3FF00;">
            # Marketing Digital<br>
            streamlit run visualizaciones/apps/marketing_app.py<br><br>
            # People Analytics<br>
            streamlit run visualizaciones/apps/rrhh_app.py<br><br>
            # Customer Support<br>
            streamlit run visualizaciones/apps/customer_support_app.py
            </code>
        </div>
        <p style="color: #A1A1AA; font-size: 0.9rem;">
            Cada dashboard es una aplicación independiente con datos ficticios pero realistas para demostración.
        </p>
    </div>
    """, unsafe_allow_html=True)

def render_automatizacion():
    """Renderizar página de Procesos y Automatización"""

    st.markdown("""
    <div style="text-align: center; margin-bottom: 3rem;">
        <h1>Procesos y Automatización</h1>
        <h3 style="color: #00F5D4;">ETL, Pipelines y Flujos de Datos</h3>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    ### Automatización de Flujos de Datos

    Esta sección muestra mi experiencia en **diseño de procesos ETL**, **automatización de reportes**
    y **construcción de pipelines de datos** que eliminen trabajo manual y reduzcan errores.
    """)

    # Tabs para diferentes tipos de automatización
    tab1, tab2, tab3 = st.tabs(["Arquitectura ETL", "Automatizaciones", "Herramientas"])

    with tab1:
        st.markdown("#### Diseño de Procesos Bronze → Silver → Gold")

        # Diagrama de flujo visual
        st.markdown("""
        <div style="background: rgba(30, 30, 46, 0.6); padding: 2rem; border-radius: 15px; margin-bottom: 2rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <div style="text-align: center; margin: 1rem;">
                    <div style="width: 100px; height: 100px; background: #FF6F3C; border-radius: 50%;
                                display: flex; align-items: center; justify-content: center; margin: 0 auto 1rem auto;">
                        <span style="font-size: 2rem;">BRONZE</span>
                    </div>
                    <h4 style="color: #FF6F3C;">BRONZE</h4>
                    <p style="color: #A1A1AA; font-size: 0.9rem;">Datos crudos<br>Múltiples fuentes</p>
                </div>

                <div style="color: #B3FF00; font-size: 2rem; margin: 1rem;">→</div>

                <div style="text-align: center; margin: 1rem;">
                    <div style="width: 100px; height: 100px; background: #9D4EDD; border-radius: 50%;
                                display: flex; align-items: center; justify-content: center; margin: 0 auto 1rem auto;">
                        <span style="font-size: 2rem;">SILVER</span>
                    </div>
                    <h4 style="color: #9D4EDD;">SILVER</h4>
                    <p style="color: #A1A1AA; font-size: 0.9rem;">Datos limpios<br>Validados</p>
                </div>

                <div style="color: #B3FF00; font-size: 2rem; margin: 1rem;">→</div>

                <div style="text-align: center; margin: 1rem;">
                    <div style="width: 100px; height: 100px; background: #00F5D4; border-radius: 50%;
                                display: flex; align-items: center; justify-content: center; margin: 0 auto 1rem auto;">
                        <span style="font-size: 2rem;">GOLD</span>
                    </div>
                    <h4 style="color: #00F5D4;">GOLD</h4>
                    <p style="color: #A1A1AA; font-size: 0.9rem;">Datos agregados<br>Listos para BI</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Ejemplo de código ETL
        st.markdown("**Ejemplo de Pipeline en Python/PySpark:**")

        etl_code = """
# ETL Pipeline - Ejemplo Simplificado
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, isnan, count

def bronze_to_silver(spark, bronze_path, silver_path):
    # Cargar datos bronze
    df_bronze = spark.read.parquet(bronze_path)

    # Limpieza y validación
    df_silver = df_bronze.filter(
        col("customer_id").isNotNull() &
        col("transaction_amount") > 0
    ).withColumn(
        "transaction_date",
        to_date(col("transaction_date"), "yyyy-MM-dd")
    )

    # Guardar en capa Silver
    df_silver.write.mode("overwrite").parquet(silver_path)
    return df_silver

def silver_to_gold(spark, silver_path, gold_path):
    # Cargar datos silver
    df_silver = spark.read.parquet(silver_path)

    # Agregaciones para BI
    df_gold = df_silver.groupBy("customer_id", "month").agg(
        sum("transaction_amount").alias("total_spent"),
        count("transaction_id").alias("transaction_count"),
        avg("transaction_amount").alias("avg_transaction")
    )

    # Guardar en capa Gold
    df_gold.write.mode("overwrite").parquet(gold_path)
    return df_gold
        """

        st.code(etl_code, language='python')

    with tab2:
        st.markdown("#### Automatizaciones Inteligentes")

        auto_col1, auto_col2 = st.columns(2)

        with auto_col1:
            st.markdown("""
            **Ejemplos de Automatizaciones Implementadas:**

            **Reportes Automáticos por Email**
            - Dashboards semanales de KPIs
            - Alertas cuando métricas superan umbrales
            - Resúmenes ejecutivos automáticos

            **Sincronización de Datos**
            - Google Sheets → Base de datos
            - APIs externas → Data Lake
            - CRM → Sistema de reportes

            **Monitoreo y Alertas**
            - Calidad de datos en tiempo real
            - Notificaciones de fallos en ETL
            - Métricas de performance del sistema
            """)

        with auto_col2:
            # Simulación de notificación
            st.markdown(f"""
            <div style="background: rgba(179, 255, 0, 0.1); padding: 1.5rem; border-radius: 12px;
                        border: 2px solid #B3FF00; margin-bottom: 1rem;">
                <h5 style="color: #B3FF00;">Alerta Automática</h5>
                <p style="color: #EAEAEA; margin-bottom: 0.5rem;">
                    <strong>ETL Process Completed</strong>
                </p>
                <p style="color: #A1A1AA; font-size: 0.9rem; margin-bottom: 0.5rem;">
                    Bronze → Silver: 15,847 registros procesados<br>
                    Silver → Gold: 8,923 agregaciones creadas<br>
                    Tiempo total: 4.2 minutos
                </p>
                <p style="color: #6B7280; font-size: 0.8rem;">
                    Enviado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
                </p>
            </div>
            """, unsafe_allow_html=True)

            # Código de automatización
            st.markdown("**Google Apps Script - Ejemplo:**")
            st.code("""
function enviarReporteAutomatico() {
  // Obtener datos de la hoja
  const sheet = SpreadsheetApp.getActiveSheet();
  const data = sheet.getDataRange().getValues();

  // Generar resumen
  const totalVentas = data.reduce((sum, row) => sum + row[2], 0);
  const promedioSatisfaccion = calcularPromedio(data, 3);

  // Enviar email automático
  MailApp.sendEmail({
    to: 'equipo@empresa.com',
    subject: 'Reporte Semanal Automático',
    htmlBody: `
      <h3>Resumen Semanal</h3>
      <p>Ventas Totales: $${totalVentas}</p>
      <p>Satisfacción: ${promedioSatisfaccion}/5</p>
    `
  });
}
            """, language='javascript')

    with tab3:
        st.markdown("#### Stack Tecnológico")

        # Herramientas organizadas por categoría
        tools_col1, tools_col2, tools_col3 = st.columns(3)

        with tools_col1:
            st.markdown("""
            <div style="background: rgba(30, 30, 46, 0.8); padding: 1.5rem; border-radius: 12px; border: 1px solid #B3FF00;">
                <h5 style="color: #B3FF00;">ETL & Pipelines</h5>
                <ul style="color: #A1A1AA; font-size: 0.9rem;">
                    <li>Microsoft Fabric</li>
                    <li>PySpark</li>
                    <li>Apache Airflow</li>
                    <li>Google Cloud Dataflow</li>
                    <li>Azure Data Factory</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with tools_col2:
            st.markdown("""
            <div style="background: rgba(30, 30, 46, 0.8); padding: 1.5rem; border-radius: 12px; border: 1px solid #00F5D4;">
                <h5 style="color: #00F5D4;">Automatización</h5>
                <ul style="color: #A1A1AA; font-size: 0.9rem;">
                    <li>Google Apps Script</li>
                    <li>Python (schedule, APScheduler)</li>
                    <li>Zapier</li>
                    <li>Microsoft Power Automate</li>
                    <li>Cron Jobs</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

        with tools_col3:
            st.markdown("""
            <div style="background: rgba(30, 30, 46, 0.8); padding: 1.5rem; border-radius: 12px; border: 1px solid #9D4EDD;">
                <h5 style="color: #9D4EDD;">Cloud & Storage</h5>
                <ul style="color: #A1A1AA; font-size: 0.9rem;">
                    <li>Google Cloud Platform</li>
                    <li>Microsoft Azure</li>
                    <li>Amazon S3</li>
                    <li>BigQuery</li>
                    <li>Azure SQL Database</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()