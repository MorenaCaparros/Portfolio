import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import openai
import groq
import json
import re
import os
import base64
import io
from typing import Dict, Any, Tuple, List
from dotenv import load_dotenv
from style_config import get_custom_css, get_plotly_theme, COLOR_PALETTE
# Removed streamlit_sortables dependency - using native implementation

# Load environment variables
load_dotenv()

# Configure page
st.set_page_config(
    page_title="Chat con tus Datos - Tickets de Soporte",
    page_icon="🎫",
    layout="wide"
)

# Load and cache the dataset
@st.cache_data
def load_data():
    """Load the support tickets dataset"""
    df = pd.read_csv('visualizaciones/datasets/customer_support.csv')
    df['fecha'] = pd.to_datetime(df['fecha'])
    df['mes'] = df['fecha'].dt.to_period('M')
    df['año'] = df['fecha'].dt.year
    return df

def show_user_manual(df):
    """Display comprehensive user manual"""
    st.markdown("---")

    # Main manual section
    st.header("Manual de Usuario")

    # Dataset explanation
    with st.expander("**Entendiendo el Dataset**", expanded=True):
        st.markdown("""
        ### ¿Qué son los Tickets de Soporte?

        Cada fila representa un **ticket de soporte** - una consulta o problema que un cliente reportó al equipo de atención.

        ### Columnas del Dataset:
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            **ticket_id:** Identificador único del ticket

            **fecha:** Cuándo se creó el ticket (YYYY-MM-DD)

            **tipo:** Categoría del problema:
            - **Facturación**: Problemas con pagos, facturas
            - **Técnico**: Fallas del sistema, bugs
            - **Acceso**: Problemas de login, contraseñas
            - **General**: Consultas generales
            - **Producto**: Dudas sobre funcionalidades
            - **Cancelación**: Solicitudes de baja
            """)

        with col2:
            st.markdown("""
            **tiempo_resolucion_horas:** Cuánto tardó en resolverse (en horas)

            **satisfaccion:** Calificación del cliente (1-5):
            - **1** = Muy insatisfecho
            - **2** = Insatisfecho
            - **3** = Neutral
            - **4** = Satisfecho
            - **5** = Muy satisfecho

            **canal:** Cómo contactó el cliente:
            - **Chat**: Chat en vivo
            - **Email**: Correo electrónico
            - **Teléfono**: Llamada telefónica
            - **WhatsApp**: Mensaje de WhatsApp
            """)

        st.info(f"""
        **Tu dataset tiene:**
        - **{len(df):,} tickets** en total
        - Desde **{df['fecha'].min().strftime('%d/%m/%Y')}** hasta **{df['fecha'].max().strftime('%d/%m/%Y')}**
        - Tiempo promedio de resolución: **{df['tiempo_resolucion_horas'].mean():.1f} horas**
        - Satisfacción promedio: **{df['satisfaccion'].mean():.1f}/5** ({'Neutral' if df['satisfaccion'].mean() < 3.5 else 'Buena'})
        """)

    # Query types section
    with st.expander("**Tipos de Consultas que Puedes Hacer**"):

        tab1, tab2, tab3, tab4 = st.tabs(["Estadísticas", "Gráficos", "Filtros", "Comparaciones"])

        with tab1:
            st.markdown("""
            ### Consultas de Estadísticas

            **Ejemplos de preguntas:**
            - "¿Cuál es el tiempo promedio de resolución?"
            - "¿Cuántos tickets hay en total?"
            - "¿Cuál es la satisfacción promedio?"
            - "¿Qué tipo de ticket es más frecuente?"
            - "¿Cuántos tickets se resolvieron en menos de 24 horas?"
            - "¿Cuál es el tiempo máximo de resolución?"

            **Lo que verás:** Números, porcentajes, tablas con conteos
            """)

        with tab2:
            st.markdown("""
            ### Gráficos Disponibles

            **Gráficos de Barras:**
            - "Gráfico de barras de tickets por tipo"
            - "Satisfacción promedio por canal en barras"

            **Gráficos de Líneas:**
            - "Evolución de tickets por mes"
            - "Tendencia de satisfacción por mes"

            **Gráficos de Torta:**
            - "Distribución de tickets por canal en torta"
            - "Porcentaje de tipos de ticket en pie chart"

            **Histogramas:**
            - "Histograma de tiempo de resolución"
            - "Distribución de satisfacción en histograma"

            **Mapas de Calor:**
            - "Mapa de calor de satisfacción por tipo y canal"

            **Gráficos de Dispersión:**
            - "Relación entre tiempo y satisfacción en scatter plot"
            """)

        with tab3:
            st.markdown("""
            ### Consultas con Filtros

            **Por Tiempo:**
            - "Tickets de los últimos 3 meses"
            - "Tickets de 2024"
            - "Tickets de enero a marzo"

            **Por Tipo:**
            - "Solo tickets técnicos"
            - "Tickets de facturación y acceso"

            **Por Satisfacción:**
            - "Tickets con satisfacción mayor a 4"
            - "Clientes insatisfechos (satisfacción menor a 3)"

            **Por Canal:**
            - "Tickets que llegaron por email"
            - "Comparar chat vs teléfono"
            """)

        with tab4:
            st.markdown("""
            ### Comparaciones Avanzadas

            **Tiempo vs Satisfacción:**
            - "Relación entre tiempo de resolución y satisfacción"
            - "¿Los tickets rápidos tienen mejor satisfacción?"

            **Entre Canales:**
            - "¿Qué canal resuelve más rápido?"
            - "Comparar satisfacción entre chat y email"

            **Entre Tipos:**
            - "Tiempo promedio por tipo de ticket"
            - "¿Qué tipo genera más satisfacción?"

            **Tendencias Temporales:**
            - "¿Mejoró la satisfacción con el tiempo?"
            - "¿Hay más tickets en ciertos meses?"
            """)

    # Tips section
    with st.expander("**Consejos para Mejores Resultados**"):
        st.markdown("""
        ### Buenas Prácticas:

        **Sé específico:**
        - "Tiempo promedio de resolución para tickets técnicos"
        - Evita: "Dame información"

        **Pide gráficos cuando quieras visualizar:**
        - "Gráfico de barras de satisfacción por canal"
        - "Evolución mensual en líneas"

        **Usa términos del dataset:**
        - "tipo", "canal", "satisfaccion", "tiempo_resolucion_horas"
        - "Facturación", "Técnico", "Chat", "Email"

        **Para fechas:**
        - "Tickets de 2024"
        - "Últimos 6 meses"
        - "Entre enero y marzo"

        ### Evita:
        - Preguntas muy vagas
        - Solicitar datos que no existen en el dataset
        - Preguntas sobre clientes específicos (no hay nombres)
        """)

    # Quick start examples
    st.markdown("### **Prueba Estos Ejemplos**")

    example_queries = [
        "¿Cuál es el tiempo promedio de resolución?",
        "Gráfico de barras de tickets por tipo",
        "¿Qué canal tiene mejor satisfacción?",
        "Evolución de tickets por mes",
        "Tickets con satisfacción mayor a 4",
        "Comparar tiempo de resolución entre chat y email"
    ]

    cols = st.columns(2)
    for i, query in enumerate(example_queries):
        with cols[i % 2]:
            if st.button(f"📋 {query}", key=f"example_{i}"):
                # Set the query to be executed when API key is available
                st.session_state.example_query = query
                st.success(f"✅ Consulta seleccionada: **{query}**")
                st.info("💡 **Próximo paso:** Ingresa tu API key de Groq (gratis) o OpenAI arriba para ejecutar esta consulta automáticamente")
                st.markdown("---")

def generate_chart_title(query: str) -> str:
    """Generate a smart title for charts based on the query"""
    query_lower = query.lower()

    if 'tiempo' in query_lower and 'resolucion' in query_lower:
        return 'Análisis de Tiempo de Resolución'
    elif 'satisfaccion' in query_lower:
        return 'Análisis de Satisfacción del Cliente'
    elif 'tipo' in query_lower and 'ticket' in query_lower:
        return 'Distribución por Tipo de Ticket'
    elif 'canal' in query_lower:
        return 'Análisis por Canal de Contacto'
    elif 'evolucion' in query_lower or 'mes' in query_lower:
        return 'Evolución Temporal'
    elif 'comparar' in query_lower or 'vs' in query_lower:
        return 'Análisis Comparativo'
    else:
        # Extract key words and create a title
        words = query.split()
        important_words = [w for w in words if len(w) > 3 and w.lower() not in ['grafico', 'chart', 'mostrar', 'crear']]
        if important_words:
            return f"Análisis: {' '.join(important_words[:3]).title()}"
        return 'Análisis de Datos'

def save_chart_as_image(fig, title: str) -> str:
    """Save chart as base64 encoded image"""
    img_bytes = fig.to_image(format="png", width=800, height=600)
    img_base64 = base64.b64encode(img_bytes).decode()
    return img_base64

def get_chart_options() -> List[str]:
    """Get available chart type options"""
    return [
        'Gráfico de Barras',
        'Gráfico de Líneas',
        'Gráfico de Torta/Pie',
        'Histograma',
        'Gráfico de Dispersión',
        'Mapa de Calor',
        'Gráfico de Área'
    ]

class TicketAnalyzer:
    def __init__(self, df: pd.DataFrame, provider: str, api_key: str):
        self.df = df
        self.provider = provider
        if provider == "OpenAI":
            self.client = openai.OpenAI(api_key=api_key)
            self.model = "gpt-3.5-turbo"
        elif provider == "Groq":
            self.client = groq.Groq(api_key=api_key)
            self.model = "llama-3.1-8b-instant"

    def detect_query_type(self, query: str) -> str:
        """Detecta el tipo de consulta para sugerir dashboards contextuales"""
        query_lower = query.lower()

        if any(word in query_lower for word in ['satisfaccion', 'satisfacción', 'rating', 'calificacion']):
            return 'satisfaction'
        elif any(word in query_lower for word in ['tiempo', 'resolucion', 'resolución', 'horas', 'rapidez']):
            return 'time'
        elif any(word in query_lower for word in ['canal', 'canales', 'chat', 'email', 'telefono', 'whatsapp']):
            return 'channel'
        elif any(word in query_lower for word in ['tipo', 'tipos', 'categoria', 'categoría', 'facturacion', 'tecnico']):
            return 'type'
        elif any(word in query_lower for word in ['mes', 'meses', 'año', 'evolucion', 'evolución', 'tendencia', 'tiempo']):
            return 'temporal'
        elif any(word in query_lower for word in ['grafico', 'gráfico', 'chart', 'visualizacion', 'visualización']):
            return 'visualization'
        else:
            return 'general'

    def generate_contextual_insights(self, query_type: str, original_result) -> dict:
        """Genera insights contextuales basados en el tipo de consulta"""
        insights = {}

        if query_type == 'satisfaction':
            # Dashboard de satisfacción
            insights['satisfaction_by_channel'] = self.df.groupby('canal')['satisfaccion'].mean().sort_values(ascending=False)
            insights['satisfaction_by_type'] = self.df.groupby('tipo')['satisfaccion'].mean().sort_values(ascending=False)
            insights['satisfaction_distribution'] = self.df['satisfaccion'].value_counts().sort_index()

        elif query_type == 'time':
            # Dashboard de tiempo
            insights['time_by_channel'] = self.df.groupby('canal')['tiempo_resolucion_horas'].mean().sort_values()
            insights['time_by_type'] = self.df.groupby('tipo')['tiempo_resolucion_horas'].mean().sort_values()
            insights['time_satisfaction_correlation'] = self.df[['tiempo_resolucion_horas', 'satisfaccion']].corr().iloc[0,1]

        elif query_type == 'channel':
            # Dashboard de canales
            insights['tickets_by_channel'] = self.df['canal'].value_counts()
            insights['avg_time_by_channel'] = self.df.groupby('canal')['tiempo_resolucion_horas'].mean().sort_values()
            insights['satisfaction_by_channel'] = self.df.groupby('canal')['satisfaccion'].mean().sort_values(ascending=False)

        elif query_type == 'type':
            # Dashboard de tipos
            insights['tickets_by_type'] = self.df['tipo'].value_counts()
            insights['avg_time_by_type'] = self.df.groupby('tipo')['tiempo_resolucion_horas'].mean().sort_values()
            insights['satisfaction_by_type'] = self.df.groupby('tipo')['satisfaccion'].mean().sort_values(ascending=False)

        elif query_type == 'temporal':
            # Dashboard temporal
            monthly_data = self.df.groupby(self.df['fecha'].dt.to_period('M')).agg({
                'ticket_id': 'count',
                'tiempo_resolucion_horas': 'mean',
                'satisfaccion': 'mean'
            }).round(2)
            insights['monthly_evolution'] = monthly_data

        return insights

    def get_system_prompt(self) -> str:
        """Generate system prompt with dataset context"""
        sample_data = self.df.head(3).to_dict('records')
        columns_info = {
            'ticket_id': 'Identificador único del ticket',
            'fecha': 'Fecha de creación (formato YYYY-MM-DD). Para filtrar por año usar: df["fecha"].dt.year == 2024',
            'tipo': f'Tipo de reclamo. Valores posibles: {list(self.df["tipo"].unique())}',
            'tiempo_resolucion_horas': 'Tiempo en horas hasta la resolución',
            'satisfaccion': 'Rating de satisfacción del 1 al 5',
            'canal': f'Canal de contacto. Valores posibles: {list(self.df["canal"].unique())}'
        }

        return f"""Eres un asistente experto en análisis de datos de tickets de soporte al cliente.

Tienes acceso a un dataset con las siguientes columnas:
{json.dumps(columns_info, indent=2, ensure_ascii=False)}

Ejemplos de datos:
{json.dumps(sample_data, indent=2, ensure_ascii=False, default=str)}

El dataset tiene {len(self.df)} registros desde {self.df['fecha'].min().strftime('%Y-%m-%d')} hasta {self.df['fecha'].max().strftime('%Y-%m-%d')}.

Tu tarea es convertir consultas en lenguaje natural a código Python que use pandas para analizar los datos.

INSTRUCCIONES IMPORTANTES:
1. PRIMERO: Evalúa si la consulta se puede responder con los datos disponibles del dataset de tickets de soporte
2. Si la consulta NO está relacionada con tickets de soporte, tiempo de resolución, satisfacción, canales, tipos de problemas o fechas, responde con: "ERROR_FUERA_DE_CONTEXTO: Esta consulta no se puede responder con los datos de tickets de soporte disponibles"
3. Si la consulta SÍ está relacionada con los datos, genera código Python válido que use pandas
4. El DataFrame se llama 'df'
5. Para consultas que requieren gráficos, incluye el código para generar visualizaciones con plotly
6. Responde SOLO con código Python válido o el mensaje de error, sin explicaciones adicionales
7. Si la consulta requiere agrupaciones o cálculos, úsalos
8. Para fechas, usa operaciones de pandas como df['fecha'].dt
9. Para filtrar por año: df[df['fecha'].dt.year == 2024]
10. Para conteos usa len() en lugar de .shape[0]
11. Para gráficos de tiempo, agrupa por 'mes' o 'año' según corresponda
12. IMPORTANTE: La última línea debe ser una expresión que devuelva el resultado (sin print)
13. Si necesitas mostrar texto, asigna el resultado a una variable y pon la variable al final

EJEMPLOS:
Consulta: "¿Cuál es el tiempo promedio de resolución?"
Respuesta: df['tiempo_resolucion_horas'].mean()

Consulta: "Tickets por tipo"
Respuesta: df['tipo'].value_counts()

Consulta: "¿Qué tipo tiene más tickets?"
Respuesta: df['tipo'].value_counts().idxmax()

Consulta: "Tickets de 2024"
Respuesta: len(df[df['fecha'].dt.year == 2024])

Consulta: "Cantidad de tickets en 2024"
Respuesta: len(df[df['fecha'].dt.year == 2024])

Consulta: "Gráfico de barras de tickets por tipo"
Respuesta:
import plotly.express as px
data = df['tipo'].value_counts().reset_index()
fig = px.bar(data, x='tipo', y='count', title='Tickets por Tipo', color_discrete_sequence=color_discrete_sequence)
fig

Consulta: "Gráfico de líneas de tickets por mes"
Respuesta:
import plotly.express as px
monthly_data = df.groupby('mes').size().reset_index(name='count')
monthly_data['mes'] = monthly_data['mes'].astype(str)
fig = px.line(monthly_data, x='mes', y='count', title='Evolución de Tickets por Mes', color_discrete_sequence=color_discrete_sequence)
fig

Consulta: "Gráfico de torta de canales"
Respuesta:
import plotly.express as px
data = df['canal'].value_counts().reset_index()
fig = px.pie(data, values='count', names='canal', title='Distribución por Canal', color_discrete_sequence=color_discrete_sequence)
fig

Consulta: "Histograma de tiempo de resolución"
Respuesta:
import plotly.express as px
fig = px.histogram(df, x='tiempo_resolucion_horas', title='Distribución del Tiempo de Resolución', color_discrete_sequence=color_discrete_sequence)
fig

Consulta: "Scatter plot de tiempo vs satisfacción"
Respuesta:
import plotly.express as px
fig = px.scatter(df, x='tiempo_resolucion_horas', y='satisfaccion', title='Tiempo vs Satisfacción', color_discrete_sequence=color_discrete_sequence)
fig"""

    def process_query(self, query: str) -> Tuple[str, Any, str]:
        """Process natural language query and return code, result, and chart type"""
        try:
            messages = [
                {"role": "system", "content": self.get_system_prompt()},
                {"role": "user", "content": query}
            ]

            if self.provider == "OpenAI":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=0.1,
                    max_tokens=500
                )
            elif self.provider == "Groq":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=0.1,
                    max_tokens=500
                )

            code = response.choices[0].message.content.strip()

            # Check if the query is out of context
            if "ERROR_FUERA_DE_CONTEXTO:" in code:
                error_message = code.replace("ERROR_FUERA_DE_CONTEXTO:", "").strip()
                return code, error_message, "error"

            # Clean the code
            code = re.sub(r'```python\n?', '', code)
            code = re.sub(r'```\n?', '', code)

            # Execute the code with custom theme
            local_vars = {
                'df': self.df,
                'px': px,
                'go': go,
                'pd': pd,
                'color_discrete_sequence': COLOR_PALETTE['chart_colors']
            }
            exec(code, globals(), local_vars)

            # Check if a figure was created and apply custom theme
            chart = None
            if 'fig' in local_vars:
                chart = local_vars['fig']
                # Apply custom theme to the chart
                plotly_theme = get_plotly_theme()
                chart.update_layout(**plotly_theme['layout'])
                # Ensure responsive design
                chart.update_layout(
                    autosize=True,
                    margin=dict(l=20, r=20, t=40, b=20),
                    font=dict(family="Inter, sans-serif")
                )

            # Get the result
            result = None
            code_lines = code.strip().split('\n')

            # Try to get result from the last expression or assignment
            for line in reversed(code_lines):
                line = line.strip()
                if not line or line.startswith(('import ', 'fig', 'plt', 'print(')):
                    continue

                try:
                    # If it's an assignment, try to get the variable
                    if '=' in line and not line.startswith(('==', '!=', '<=', '>=')):
                        var_name = line.split('=')[0].strip()
                        if var_name in local_vars:
                            result = local_vars[var_name]
                            break
                    else:
                        # Try to evaluate the expression
                        result = eval(line, globals(), local_vars)
                        break
                except Exception as e:
                    # Si hay error, intenta formas alternativas
                    try:
                        # Para consultas de conteo, intentar con len()
                        if '.shape[0]' in line:
                            new_line = line.replace('.shape[0]', '')
                            filtered_df = eval(new_line, globals(), local_vars)
                            result = len(filtered_df)
                            break
                        # Para consultas con años, verificar la columna
                        elif "'año'" in line or '"año"' in line:
                            # Reemplazar año por fecha.dt.year
                            new_line = line.replace("['año']", "['fecha'].dt.year").replace('["año"]', '["fecha"].dt.year')
                            result = eval(new_line, globals(), local_vars)
                            break
                    except:
                        continue

            # If no result found, try executing and capturing print statements
            if result is None:
                import io
                import sys
                old_stdout = sys.stdout
                sys.stdout = captured_output = io.StringIO()
                try:
                    exec(code, globals(), local_vars)
                    output = captured_output.getvalue()
                    if output.strip():
                        result = output.strip()
                finally:
                    sys.stdout = old_stdout

            return code, result, chart

        except Exception as e:
            return f"Error: {str(e)}", None, None

def main():
    # Apply custom CSS
    st.markdown(get_custom_css(), unsafe_allow_html=True)


    # Initialize session state
    if 'query_history' not in st.session_state:
        st.session_state.query_history = []
    if 'saved_charts' not in st.session_state:
        st.session_state.saved_charts = []
    if 'active_charts' not in st.session_state:
        st.session_state.active_charts = []
    if 'chart_positions' not in st.session_state:
        st.session_state.chart_positions = {'col1': [], 'col2': [], 'col3': [], 'col4': []}
    if 'chart_storage' not in st.session_state:
        st.session_state.chart_storage = []
    if 'editing_chart' not in st.session_state:
        st.session_state.editing_chart = None

    st.title("Chat con tus Datos - Tickets de Soporte")
    st.markdown("Consulta el dataset de tickets de soporte usando lenguaje natural")

    # Load data
    try:
        df = load_data()
        st.success(f"Dataset cargado: {len(df)} tickets desde {df['fecha'].min().strftime('%Y-%m-%d')} hasta {df['fecha'].max().strftime('%Y-%m-%d')}")
    except FileNotFoundError:
        st.error("No se encontró el archivo de datos de customer support. Verifica que esté en: visualizaciones/datasets/customer_support.csv")
        return

    # Provider selection
    st.sidebar.markdown("### Proveedor de IA")
    provider = st.sidebar.selectbox(
        "Selecciona el proveedor:",
        ["Groq (Llama-3) - GRATIS", "OpenAI (GPT-3.5)"],
        help="Groq es una opción gratuita con modelos open-source muy rápidos"
    )

    # API Key input
    provider_name = "OpenAI" if "OpenAI" in provider else "Groq"

    if provider_name == "OpenAI":
        # Try to get from environment first
        env_key = os.getenv("OPENAI_API_KEY")
        api_key = st.sidebar.text_input(
            "OpenAI API Key",
            value=env_key if env_key else "",
            type="password",
            help="Ingresa tu API key de OpenAI o configúrala en .env"
        )
        api_info = "[Obtener API Key](https://platform.openai.com/api-keys)"
    else:
        # Try to get from environment first
        env_key = os.getenv("GROQ_API_KEY")
        api_key = st.sidebar.text_input(
            "Groq API Key",
            value=env_key if env_key else "",
            type="password",
            help="Ingresa tu API key de Groq (GRATIS) o configúrala en .env"
        )
        api_info = "[Obtener API Key GRATIS](https://console.groq.com/keys)"

    st.sidebar.markdown(api_info)

    if not api_key:
        st.warning(f"Ingresa tu API Key de {provider_name} en la barra lateral para continuar")

        # Show comprehensive user manual
        show_user_manual(df)

        # Show dataset preview
        st.subheader("Vista previa del dataset")
        st.dataframe(df.head(10))

        # Show basic stats with custom styling
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Tickets", f"{len(df):,}")

        with col2:
            avg_time = df['tiempo_resolucion_horas'].mean()
            time_delta = "Rápido" if avg_time <= 16 else "Moderado" if avg_time <= 32 else "Lento"
            st.metric("Tiempo Promedio", f"{avg_time:.1f}h", delta=time_delta)

        with col3:
            avg_satisfaction = df['satisfaccion'].mean()
            satisfaction_delta = "Excelente" if avg_satisfaction >= 4 else "Buena" if avg_satisfaction >= 3.5 else "Regular" if avg_satisfaction >= 3 else "Baja"
            st.metric("Satisfacción", f"{avg_satisfaction:.1f}/5", delta=satisfaction_delta)

        with col4:
            st.metric("Categorías", df['tipo'].nunique())

        return

    # Initialize analyzer
    analyzer = TicketAnalyzer(df, provider_name, api_key)

    # Quick Edit for Saved Charts
    if getattr(st.session_state, 'quick_edit_chart', None) is not None:
        edit_idx = st.session_state.quick_edit_chart
        if edit_idx < len(st.session_state.chart_storage):
            chart_to_edit = st.session_state.chart_storage[edit_idx]

            st.markdown("---")
            st.subheader("✏️ Edición Rápida")

            col1, col2, col3 = st.columns([2, 2, 1])
            with col1:
                new_title = st.text_input("Nuevo título:", value=chart_to_edit['title'], key="quick_edit_title")
            with col2:
                new_desc = st.text_input("Nueva descripción:", value=chart_to_edit.get('description', ''), key="quick_edit_desc")
            with col3:
                if st.button("✅ Guardar", key="save_quick_edit"):
                    st.session_state.chart_storage[edit_idx]['title'] = new_title
                    st.session_state.chart_storage[edit_idx]['description'] = new_desc
                    st.session_state.quick_edit_chart = None
                    st.success("✅ Actualizado!")
                    st.rerun()
                if st.button("❌ Cancelar", key="cancel_quick_edit"):
                    st.session_state.quick_edit_chart = None
                    st.rerun()


    # Show provider info
    if provider_name == "Groq":
        st.info("**Usando Groq con Llama-3**: Modelo open-source súper rápido y GRATIS")
    else:
        st.info("**Usando OpenAI GPT-3.5**: Modelo avanzado de OpenAI")

    # Query input with auto-fill from examples
    default_query = getattr(st.session_state, 'example_query', '')
    if default_query:
        # Clear the example query after using it once
        del st.session_state.example_query

    # Handle selected query from quick buttons
    selected_query = getattr(st.session_state, 'selected_query', '')
    if selected_query:
        default_query = selected_query
        del st.session_state.selected_query

    query = st.text_input(
        "Haz tu consulta en lenguaje natural:",
        value=default_query,
        placeholder="Ej: ¿Cuál es el tiempo promedio de resolución por tipo de ticket?"
    )

    # Quick examples when API key is available
    if not query:
        st.markdown("### 🚀 Consultas Rápidas")
        quick_examples = [
            "¿Cuál es el tiempo promedio de resolución?",
            "Gráfico de barras de tickets por tipo",
            "Evolución de tickets por mes",
            "¿Qué canal tiene mejor satisfacción?"
        ]

        cols = st.columns(2)
        for i, example in enumerate(quick_examples):
            with cols[i % 2]:
                if st.button(f"📊 {example}", key=f"quick_example_{i}"):
                    st.session_state.selected_query = example
                    st.rerun()

    if query:
        with st.spinner("Procesando consulta..."):
            code, result, chart = analyzer.process_query(query)

        # Check if query was out of context
        if chart == "error":
            st.error("🚫 Consulta fuera del contexto de datos")
            st.warning(f"**Explicación:** {result}")
            st.info("💡 **Sugerencia:** Este dataset contiene información sobre tickets de soporte al cliente. Pregunta sobre satisfacción, tiempo de resolución, canales de contacto, tipos de problemas, o tendencias temporales.")

            # Add to history even for errors
            timestamp = datetime.now().strftime("%H:%M:%S")
            history_entry = {
                'query': query,
                'timestamp': timestamp,
                'type': 'error',
                'result_type': 'error',
                'title': 'Consulta fuera de contexto',
                'code': 'N/A',
                'result': result
            }
            st.session_state.query_history.append(history_entry)
        else:
            # Detectar tipo de consulta para dashboard contextual
            query_type = analyzer.detect_query_type(query)

            # Generate smart title for charts
            chart_title = generate_chart_title(query) if chart else None
            if chart and chart_title:
                chart.update_layout(title=chart_title)

            # Agregar al historial
            timestamp = datetime.now().strftime("%H:%M:%S")
            history_entry = {
                'query': query,
                'timestamp': timestamp,
                'type': query_type,
                'result_type': 'chart' if chart else 'data',
                'title': chart_title,
                'code': code,
                'result': result
            }
            st.session_state.query_history.append(history_entry)

            # Show generated code
            with st.expander("Ver código generado"):
                st.code(code, language='python')

            # Show results (with proper pandas handling)
            show_result = False
            if result is not None:
                try:
                    # For pandas Series/DataFrame, check if not empty
                    if isinstance(result, (pd.Series, pd.DataFrame)):
                        show_result = not result.empty
                    else:
                        show_result = True
                except:
                    show_result = True

            if show_result:
                st.subheader("Resultado Principal")

                try:
                    if isinstance(result, pd.DataFrame):
                        st.dataframe(result, use_container_width=True)
                    elif isinstance(result, pd.Series):
                        st.dataframe(result.to_frame(), use_container_width=True)
                    else:
                        st.write(result)
                except Exception as e:
                    st.error(f"Error mostrando resultado: {e}")
                    st.write("**Resultado (como texto):**", str(result))

            # Enhanced chart display with interactive options
            if chart is not None:
            col1, col2, col3, col4 = st.columns([3, 1, 1, 1])

            with col1:
                st.subheader(f"📊 {chart_title}")

            with col2:
                # Chart type selector
                chart_options = get_chart_options()
                selected_chart_type = st.selectbox(
                    "Tipo de gráfico:",
                    chart_options,
                    key=f"chart_type_{len(st.session_state.query_history)}"
                )

            with col3:
                # Enhanced Save chart button with inline form
                if st.button("💾 Guardar", key=f"save_{len(st.session_state.query_history)}"):
                    if len(st.session_state.chart_storage) < 4:
                        # Direct save with editable title and description
                        chart_data = {
                            'id': len(st.session_state.chart_storage),
                            'title': chart_title,
                            'description': f"Generado desde: {query[:100]}..." if len(query) > 100 else f"Generado desde: {query}",
                            'chart': chart,
                            'query': query,
                            'type': selected_chart_type,
                            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            'created_from_query': True
                        }
                        st.session_state.chart_storage.append(chart_data)
                        st.success(f"✅ Gráfico guardado ({len(st.session_state.chart_storage)}/4)")
                        st.balloons()
                    else:
                        st.warning("⚠️ Máximo 4 gráficos guardados. Elimina uno para guardar nuevo.")

            with col4:
                # Add to dashboard button
                if st.button("📌 Al Dashboard", key=f"dashboard_{len(st.session_state.query_history)}"):
                    if len(st.session_state.active_charts) < 4:
                        chart_data = {
                            'id': len(st.session_state.active_charts),
                            'title': chart_title,
                            'description': f"Generado desde: {query[:100]}...",
                            'chart': chart,
                            'query': query,
                            'type': selected_chart_type
                        }
                        st.session_state.active_charts.append(chart_data)
                        st.success("¡Agregado al dashboard!")
                    else:
                        st.warning("Máximo 4 gráficos en dashboard")

            # Display the chart
            st.plotly_chart(chart, use_container_width=True)

            # Dashboard contextual inteligente
            if show_result or chart is not None:
                insights = analyzer.generate_contextual_insights(query_type, result)

                if insights:
                    st.markdown("---")
                    st.subheader("Dashboard Contextual - Análisis Adicional")
                    st.info("Basado en tu consulta, aquí tienes insights relacionados que podrían interesarte:")

                    # Crear columnas para mostrar insights
                    cols = st.columns(len(insights))

                    for i, (insight_name, insight_data) in enumerate(insights.items()):
                        with cols[i % len(cols)]:
                            if insight_name == 'satisfaction_by_channel':
                                st.markdown("**Satisfacción por Canal**")
                                import plotly.express as px
                                fig = px.bar(
                                    x=insight_data.index,
                                    y=insight_data.values,
                                    title="Satisfacción Promedio por Canal",
                                    color_discrete_sequence=COLOR_PALETTE['chart_colors']
                                )
                                st.plotly_chart(fig, use_container_width=True)

                            elif insight_name == 'time_by_channel':
                                st.markdown("**Tiempo por Canal**")
                                import plotly.express as px
                                fig = px.bar(
                                    x=insight_data.index,
                                    y=insight_data.values,
                                    title="Tiempo Promedio por Canal",
                                    color_discrete_sequence=COLOR_PALETTE['chart_colors']
                                )
                                st.plotly_chart(fig, use_container_width=True)

                            elif insight_name == 'tickets_by_type':
                                st.markdown("**Distribución por Tipo**")
                                import plotly.express as px
                                fig = px.pie(
                                    values=insight_data.values,
                                    names=insight_data.index,
                                    title="Distribución de Tickets por Tipo",
                                    color_discrete_sequence=COLOR_PALETTE['chart_colors']
                                )
                                st.plotly_chart(fig, use_container_width=True)

                            elif isinstance(insight_data, pd.Series):
                                st.markdown(f"**{insight_name.replace('_', ' ').title()}**")
                                st.dataframe(insight_data.to_frame(), use_container_width=True)

            if not show_result and chart is None:
                st.error("No se pudo procesar la consulta. Intenta reformularla.")

        # Enhanced sidebar with history and saved charts
        st.sidebar.markdown("### 📋 Historial de Consultas")

        # Query history
        if st.session_state.query_history:
            # Limitar a las últimas 8 consultas
            recent_queries = st.session_state.query_history[-8:]

            for i, query_info in enumerate(reversed(recent_queries)):
                query_text = query_info['query'][:40] + "..." if len(query_info['query']) > 40 else query_info['query']

            # Usar colores según el tipo de consulta
            type_colors = {
                'satisfaction': '🟢',
                'time': '🔵',
                'channel': '🟡',
                'type': '🟣',
                'temporal': '🔴',
                'visualization': '🟠',
                'general': '⚪'
            }

                icon = type_colors.get(query_info['type'], '⚪')
                result_icon = '📊' if query_info['result_type'] == 'chart' else '📄'

                if st.sidebar.button(f"{icon}{result_icon} {query_text}", key=f"history_{i}"):
                    # Re-execute the query
                    st.session_state.repeat_query = query_info['query']
                    st.rerun()

            # Clear history button
            if st.sidebar.button("🗑️ Limpiar Historial"):
                st.session_state.query_history = []
                st.rerun()

        # Enhanced Chart Storage section
        if st.session_state.chart_storage:
            st.sidebar.markdown("### 💾 Gráficos Guardados")
            st.sidebar.progress(len(st.session_state.chart_storage) / 4, text=f"{len(st.session_state.chart_storage)}/4 espacios usados")

            for i, chart_data in enumerate(st.session_state.chart_storage):
                with st.sidebar.container():
                    # Chart preview card
                    st.markdown(f"""
                    <div style="border: 1px solid #333; border-radius: 8px; padding: 0.5rem; margin: 0.25rem 0; background: rgba(40, 40, 60, 0.3);">
                        <div style="font-weight: bold; color: #9D4EDD; font-size: 0.9rem;">{chart_data['title']}</div>
                        <div style="font-size: 0.8rem; color: #A1A1AA; margin: 0.25rem 0;">{chart_data.get('description', '')[:60]}...</div>
                        <div style="font-size: 0.7rem; color: #666;">{chart_data.get('type', 'Gráfico')} • {chart_data.get('timestamp', '')}</div>
                    </div>
                    """, unsafe_allow_html=True)

                    col1, col2, col3, col4 = st.sidebar.columns(4)
                    with col1:
                        if st.button("👁️", key=f"view_stored_{i}", help="Ver gráfico"):
                            st.session_state.show_saved_chart = i
                            st.rerun()
                    with col2:
                        if st.button("✏️", key=f"edit_stored_{i}", help="Editar"):
                            st.session_state.quick_edit_chart = i
                            st.rerun()
                    with col3:
                        if st.button("📌", key=f"add_to_dash_{i}", help="Al dashboard"):
                            if len(st.session_state.active_charts) < 4:
                                st.session_state.active_charts.append(chart_data.copy())
                                st.success("¡Agregado!")
                            else:
                                st.warning("Dashboard lleno")
                    with col4:
                        if st.button("🗑️", key=f"delete_stored_{i}", help="Eliminar"):
                            st.session_state.chart_storage.pop(i)
                            st.rerun()

            if st.sidebar.button("🗑️ Limpiar Todos"):
                st.session_state.chart_storage = []
                st.rerun()

    # Legacy saved charts migration
    elif st.session_state.saved_charts:
        st.sidebar.markdown("### 💾 Gráficos Guardados (Legacy)")
        for i, chart_data in enumerate(st.session_state.saved_charts):
            chart_name = chart_data['title'][:30] + "..." if len(chart_data['title']) > 30 else chart_data['title']

                col1, col2 = st.sidebar.columns([3, 1])
                with col1:
                    if st.button(f"📊 {chart_name}", key=f"saved_chart_{i}"):
                        st.session_state.show_saved_chart = i
                        st.rerun()

                with col2:
                    if st.button("🗑️", key=f"delete_saved_{i}"):
                        st.session_state.saved_charts.pop(i)
                        st.rerun()

        # Help section in sidebar
        with st.sidebar.expander("Ayuda Rápida"):
            st.markdown("""
            **Consultas Populares:**

            **Estadísticas:**
            - "Tiempo promedio de resolución"
            - "Satisfacción promedio por canal"

            **Gráficos:**
            - "Gráfico de barras de tipos"
            - "Evolución mensual"

            **Filtros:**
            - "Tickets con satisfacción > 4"
            - "Solo tickets técnicos"

            **Satisfacción:**
            - 1-2: Insatisfecho
            - 3: Neutral
            - 4-5: Satisfecho
            """)

        # Sidebar with quick stats
        st.sidebar.markdown("### Estadísticas Rápidas")
        st.sidebar.metric("Total Tickets", len(df))
        st.sidebar.metric("Tiempo Promedio Resolución", f"{df['tiempo_resolucion_horas'].mean():.1f}h")
        st.sidebar.metric("Satisfacción Promedio", f"{df['satisfaccion'].mean():.1f}/5")

        # Show ticket types
        st.sidebar.markdown("### Tipos de Ticket")
        tipo_counts = df['tipo'].value_counts()
        for tipo, count in tipo_counts.items():
            st.sidebar.text(f"{tipo}: {count}")

        # Show channels
        st.sidebar.markdown("### Canales")
        canal_counts = df['canal'].value_counts()
        for canal, count in canal_counts.items():
            st.sidebar.text(f"{canal}: {count}")

        # Stress Test Log Stats
        st.sidebar.markdown("### 🔥 Stress Test Stats")
        try:
            if os.path.exists('stress_test.log'):
                with open('stress_test.log', 'r') as f:
                    log_lines = f.readlines()

                success_count = sum(1 for line in log_lines if 'SUCCESS' in line)
                failed_count = sum(1 for line in log_lines if 'FAILED' in line)
                error_count = sum(1 for line in log_lines if 'ERROR' in line)

                st.sidebar.text(f"✅ Exitosas: {success_count}")
                st.sidebar.text(f"⚠️ Fallidas: {failed_count}")
                st.sidebar.text(f"❌ Errores: {error_count}")
                st.sidebar.text(f"📝 Total: {len(log_lines)}")
            else:
                st.sidebar.text("Sin intentos aún")
        except Exception as e:
            st.sidebar.text("Log no disponible")

    # Stress Test Section
    st.markdown("---")
    st.subheader("⚡ Stress Test - ¡Intenta Romperlo!")

    with st.expander("🚨 Zona de Preguntas Desafiantes", expanded=False):
        st.markdown("""
        **¿Puedes romper la IA?** 🤖💥

        Aquí puedes hacer preguntas difíciles, absurdas o imposibles para probar los límites del sistema.
        La IA no es mágica - tiene limitaciones y vamos a mostrarte dónde fallan con transparencia.
        """)

        # Stress test query input
        stress_query = st.text_area(
            "Pregunta desafiante:",
            placeholder="Ej: 'Cuántos unicornios hay en el dataset?' o 'Predice el clima del próximo año basado en los tickets'",
            help="Escribe preguntas imposibles, confusas o sin sentido para ver cómo responde la IA"
        )

        if st.button("🚀 Desafiar a la IA", type="secondary"):
            if stress_query.strip():
                st.markdown("### 🤖 Respuesta del Sistema:")

                try:
                    with st.spinner("La IA está pensando... (o confundiéndose) 🤔"):
                        code, result, chart = analyzer.process_query(stress_query)

                    # Check if query was out of context
                    if chart == "error":
                        st.error("🚫 Consulta fuera del contexto de datos")
                        st.warning(f"**Explicación:** {result}")
                        st.info("💡 **Sugerencia:** Este dataset contiene información sobre tickets de soporte al cliente. Pregunta sobre satisfacción, tiempo de resolución, canales de contacto, tipos de problemas, o tendencias temporales.")
                        log_stress_test(stress_query, "OUT_OF_CONTEXT", f"Query not related to support ticket data")
                    else:
                        # Enhanced logging system
                        def log_stress_test(query, status, details=""):
                            """Log stress test attempts with proper handling"""
                            import logging
                            from datetime import datetime

                            # Ensure log directory exists
                            log_file = 'stress_test.log'

                            # Configure logger if not already done
                            if not hasattr(log_stress_test, 'logger_configured'):
                                logging.basicConfig(
                                    filename=log_file,
                                    level=logging.INFO,
                                    format='%(asctime)s - %(levelname)s - %(message)s',
                                    filemode='a'
                                )
                                log_stress_test.logger_configured = True

                            # Log the attempt
                            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            log_message = f"Query: '{query}' | Status: {status} | Details: {details}"

                            if status == "SUCCESS":
                                logging.info(log_message)
                            else:
                                logging.warning(log_message)

                        # Check if we have valid results (handling pandas Series properly)
                        has_result = False
                        has_chart = chart is not None

                        if result is not None:
                            try:
                                # For pandas Series/DataFrame, check if not empty
                                if isinstance(result, (pd.Series, pd.DataFrame)):
                                    has_result = not result.empty
                                else:
                                    has_result = True
                            except:
                                has_result = True

                        if has_result or has_chart:
                            log_stress_test(stress_query, "SUCCESS", f"Result type: {type(result).__name__ if has_result else 'Chart'}")
                            st.success("✅ ¡La IA logró responder!")

                            if has_result:
                                st.write("**Resultado:**")
                                try:
                                    if isinstance(result, pd.DataFrame):
                                        st.dataframe(result, use_container_width=True)
                                    elif isinstance(result, pd.Series):
                                        st.dataframe(result.to_frame(), use_container_width=True)
                                    else:
                                        st.write(result)
                                except Exception as display_error:
                                    st.error(f"Error mostrando resultado: {display_error}")
                                    st.write("**Resultado (como texto):**", str(result))

                            if chart is not None:
                                st.plotly_chart(chart, use_container_width=True)

                            with st.expander("🔍 Código generado"):
                                st.code(code, language='python')

                        else:
                            log_stress_test(stress_query, "FAILED", "No result produced")
                            st.error("⚠️ Esta pregunta no se pudo responder. Intenta reformularla.")
                            st.info("💡 **¿Por qué falló?** La IA tiene limitaciones - no puede inventar datos que no existen o realizar tareas imposibles.")

                            with st.expander("🔍 Código que intentó generar"):
                                st.code(code, language='python')

                        except Exception as e:
                            # Log the failure with exception details
                            log_stress_test(stress_query, "ERROR", f"Exception: {str(e)}")
                            st.error(f"⚠️ Error del sistema: {str(e)}")
                            st.info("💡 **Transparencia:** Esto no es un bug, es un límite natural. La IA no puede manejar todas las consultas posibles.")

        # Suggested challenging queries
        st.markdown("**💡 Sugerencias de preguntas desafiantes:**")
        challenge_examples = [
            "¿Cuántos dinosaurios reportaron tickets?",
            "Predice las ventas del próximo año",
            "Gráfico de la felicidad de los empleados",
            "¿Qué piensa cada cliente sobre la vida?",
            "Correlación entre tickets y la bolsa de valores",
            "Análisis de sentimientos en idioma élfico"
        ]

        challenge_cols = st.columns(2)
        for i, example in enumerate(challenge_examples):
            with challenge_cols[i % 2]:
                if st.button(f"💥 {example}", key=f"challenge_{i}"):
                    st.session_state.selected_query = example
                    st.rerun()

    # Demo mode for testing system
    st.markdown("---")
    st.subheader("🎮 Sistema de Prueba Rápida")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("📊 Crear 3 Gráficos Demo", type="primary"):
            # Create simple demo charts for testing
            import plotly.express as px
            import numpy as np

            # Demo chart 1: Line chart
            months = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun']
            tickets = [120, 135, 105, 140, 160, 145]
            fig1 = px.line(x=months, y=tickets, title='Evolución de Tickets')
            fig1.update_layout(**get_plotly_theme()['layout'])

            # Demo chart 2: Bar chart
            canales = ['Chat', 'Email', 'Teléfono', 'WhatsApp']
            satisfaccion = [4.2, 3.8, 4.5, 4.1]
            fig2 = px.bar(x=canales, y=satisfaccion, title='Satisfacción por Canal')
            fig2.update_layout(**get_plotly_theme()['layout'])

            # Demo chart 3: Pie chart
            tipos = ['Técnico', 'Facturación', 'General', 'Acceso']
            cantidades = [35, 25, 20, 20]
            fig3 = px.pie(values=cantidades, names=tipos, title='Distribución de Tipos')
            fig3.update_layout(**get_plotly_theme()['layout'])

            # Add to storage
            demo_charts = [
                {
                    'id': 0,
                    'title': 'Evolución Mensual de Tickets',
                    'description': 'Tendencia de tickets creados por mes durante el semestre',
                    'query': 'Evolución de tickets por mes (demo)',
                    'type': 'Gráfico de Líneas',
                    'chart': fig1,
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                },
                {
                    'id': 1,
                    'title': 'Satisfacción por Canal',
                    'description': 'Comparativa de ratings promedio entre canales de contacto',
                    'query': 'Satisfacción promedio por canal (demo)',
                    'type': 'Gráfico de Barras',
                    'chart': fig2,
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                },
                {
                    'id': 2,
                    'title': 'Distribución por Tipo',
                    'description': 'Porcentaje de tickets según categoría de problema',
                    'query': 'Distribución de tipos de tickets (demo)',
                    'type': 'Gráfico de Torta',
                    'chart': fig3,
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
            ]

            st.session_state.chart_storage = demo_charts
            st.success("✅ 3 Gráficos demo guardados! Ve a la barra lateral para gestionarlos.")
            st.balloons()
            st.rerun()

    with col2:
        if st.button("📌 Llenar Dashboard"):
            # Move all stored charts to dashboard
            if st.session_state.chart_storage:
                st.session_state.active_charts = st.session_state.chart_storage.copy()
                st.success(f"✅ {len(st.session_state.active_charts)} gráficos en dashboard!")
                st.rerun()
            else:
                st.warning("Primero crea gráficos demo")

    with col3:
        if st.button("🗑️ Limpiar Todo"):
            st.session_state.chart_storage = []
            st.session_state.active_charts = []
            st.success("✅ Sistema limpio!")
            st.rerun()

    st.info("💡 **Pasos para probar:** 1) Crear gráficos demo → 2) Llenar dashboard → 3) Probar drag & drop arriba")

    # Dashboard de múltiples gráficos
    if st.session_state.active_charts:
        st.markdown("---")
        st.header("📊 Dashboard Interactivo")

        # Enhanced Dashboard layout selector
        layout_options = {
            "📊 2x2 Grid": "grid_2x2",
            "➡️ Fila Horizontal": "horizontal",
            "⬇️ Columna Vertical": "vertical",
            "📈 3+1 Layout": "three_plus_one",
            "📋 Lista Compacta": "compact_list"
        }

        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            selected_layout = st.selectbox(
                "Layout del Dashboard:",
                list(layout_options.keys()),
                help="Elige cómo organizar tus gráficos"
            )

        with col2:
            # Simple reordering options
            if len(st.session_state.active_charts) > 1:
                if st.button("🎲 Mezclar Orden", help="Orden aleatorio"):
                    import random
                    chart_indices = list(range(len(st.session_state.active_charts)))
                    random.shuffle(chart_indices)
                    reordered_charts = [st.session_state.active_charts[i] for i in chart_indices]
                    st.session_state.active_charts = reordered_charts
                    st.success("¡Gráficos reordenados aleatoriamente!")
                    st.rerun()

        with col3:
            if st.button("🗑️ Limpiar", help="Limpiar dashboard"):
                st.session_state.active_charts = []
                st.rerun()


        # Display charts based on selected layout
        layout_type = layout_options[selected_layout]

        if layout_type == "grid_2x2":
            # 2x2 Grid layout - lo que el usuario quiere
            st.markdown("### 📊 Vista Grid 2x2")

            # Dividir en filas de 2 gráficos cada una
            chart_pairs = []
            for i in range(0, len(st.session_state.active_charts), 2):
                pair = st.session_state.active_charts[i:i+2]
                chart_pairs.append(pair)

            # Renderizar cada fila
            for row_idx, chart_pair in enumerate(chart_pairs):
                cols = st.columns(len(chart_pair))

                for col_idx, chart_data in enumerate(chart_pair):
                    with cols[col_idx]:
                        render_dashboard_chart(chart_data, row_idx * 2 + col_idx)

        elif layout_type == "horizontal":
            # Fila horizontal
            cols = st.columns(len(st.session_state.active_charts))
            for i, chart_data in enumerate(st.session_state.active_charts):
                with cols[i]:
                    render_dashboard_chart(chart_data, i)

        elif layout_type == "vertical":
            # Columna vertical
            for i, chart_data in enumerate(st.session_state.active_charts):
                render_dashboard_chart(chart_data, i)

        elif layout_type == "three_plus_one":
            # Primeros 3 en columnas, el 4to abajo completo
            if len(st.session_state.active_charts) <= 3:
                cols = st.columns(len(st.session_state.active_charts))
                for i, chart_data in enumerate(st.session_state.active_charts):
                    with cols[i]:
                        render_dashboard_chart(chart_data, i)
            else:
                # Primeros 3 en columnas
                cols1 = st.columns(3)
                for i in range(3):
                    with cols1[i]:
                        render_dashboard_chart(st.session_state.active_charts[i], i)

                # Cuarto gráfico en fila completa
                if len(st.session_state.active_charts) > 3:
                    render_dashboard_chart(st.session_state.active_charts[3], 3)

        elif layout_type == "compact_list":
            # Lista compacta
            for i, chart_data in enumerate(st.session_state.active_charts):
                with st.container():
                    chart_copy = chart_data['chart'].copy() if hasattr(chart_data['chart'], 'copy') else chart_data['chart']
                    if hasattr(chart_copy, 'update_layout'):
                        chart_copy.update_layout(height=400)
                    render_dashboard_chart(chart_data, i, height=400)

def render_dashboard_chart(chart_data, index, height=None):
    """Render individual dashboard chart with simple controls"""
    # Chart header with simple controls
    header_cols = st.columns([4, 1, 1, 1])

    with header_cols[0]:
        st.subheader(f"📈 {chart_data['title']}")
        if chart_data.get('description'):
            st.caption(chart_data['description'][:100] + "..." if len(chart_data.get('description', '')) > 100 else chart_data.get('description', ''))

    with header_cols[1]:
        # Move up button
        if index > 0 and st.button("⬆️", key=f"move_up_{index}", help="Mover arriba"):
            st.session_state.active_charts[index], st.session_state.active_charts[index-1] = \
                st.session_state.active_charts[index-1], st.session_state.active_charts[index]
            st.rerun()

    with header_cols[2]:
        # Move down button
        if index < len(st.session_state.active_charts) - 1 and st.button("⬇️", key=f"move_down_{index}", help="Mover abajo"):
            st.session_state.active_charts[index], st.session_state.active_charts[index+1] = \
                st.session_state.active_charts[index+1], st.session_state.active_charts[index]
            st.rerun()

    with header_cols[3]:
        # Remove from dashboard
        if st.button("❌", key=f"remove_from_dashboard_{index}", help="Quitar del dashboard"):
            st.session_state.active_charts.pop(index)
            st.rerun()

    # Display the chart
    chart_to_display = chart_data['chart']
    if height:
        chart_to_display = chart_data['chart']
        chart_to_display.update_layout(height=height)

    st.plotly_chart(chart_to_display, use_container_width=True, key=f"dashboard_chart_{index}")

    st.markdown("---")


    # Handle repeat query
    if hasattr(st.session_state, 'repeat_query'):
        query = st.session_state.repeat_query
        delattr(st.session_state, 'repeat_query')

        with st.spinner("Repitiendo consulta..."):
            code, result, chart = analyzer.process_query(query)

        # Check if query was out of context
        if chart == "error":
            st.error("🚫 Consulta fuera del contexto de datos")
            st.warning(f"**Explicación:** {result}")
            st.info("💡 **Sugerencia:** Este dataset contiene información sobre tickets de soporte al cliente. Pregunta sobre satisfacción, tiempo de resolución, canales de contacto, tipos de problemas, o tendencias temporales.")
        else:
            st.subheader("🔄 Consulta Repetida")
            st.write(f"**Consulta:** {query}")

            if result is not None:
                if isinstance(result, pd.DataFrame):
                    st.dataframe(result, use_container_width=True)
                elif isinstance(result, pd.Series):
                    st.dataframe(result.to_frame(), use_container_width=True)
                else:
                    st.write(result)

            if chart is not None:
                st.plotly_chart(chart, use_container_width=True)

    # Show saved chart if requested
    if hasattr(st.session_state, 'show_saved_chart'):
        chart_idx = st.session_state.show_saved_chart
        delattr(st.session_state, 'show_saved_chart')

        # Check in chart_storage first, then legacy saved_charts
        chart_source = None
        saved_chart = None

        if chart_idx < len(st.session_state.chart_storage):
            saved_chart = st.session_state.chart_storage[chart_idx]
            chart_source = "storage"
        elif chart_idx < len(st.session_state.saved_charts):
            saved_chart = st.session_state.saved_charts[chart_idx]
            chart_source = "legacy"

        if saved_chart:
            st.markdown("---")
            st.subheader(f"💾 {saved_chart['title']}")

            if saved_chart.get('description'):
                st.markdown(f"**Descripción:** {saved_chart['description']}")

            st.plotly_chart(saved_chart['chart'], use_container_width=True)

            with st.expander("📋 Detalles del gráfico guardado"):
                detail_cols = st.columns(2)
                with detail_cols[0]:
                    st.write(f"**Consulta original:** {saved_chart['query']}")
                    st.write(f"**Tipo:** {saved_chart.get('type', 'N/A')}")
                    if saved_chart.get('timestamp'):
                        st.write(f"**Creado:** {saved_chart['timestamp']}")
                    if saved_chart.get('updated_at'):
                        st.write(f"**Actualizado:** {saved_chart['updated_at']}")

                with detail_cols[1]:
                    # Add to dashboard from stored chart
                    if st.button("📌 Agregar al Dashboard", key="add_stored_to_dash"):
                        if len(st.session_state.active_charts) < 4:
                            dashboard_chart = saved_chart.copy()
                            dashboard_chart['id'] = len(st.session_state.active_charts)
                            st.session_state.active_charts.append(dashboard_chart)
                            st.success("¡Agregado al dashboard!")
                            st.rerun()
                        else:
                            st.warning("Dashboard lleno (máximo 4 gráficos)")

                    # Download option
                    try:
                        img_bytes = saved_chart['chart'].to_image(format="png", width=1200, height=800)
                        st.download_button(
                            label="📷 Descargar PNG",
                            data=img_bytes,
                            file_name=f"{saved_chart['title'].replace(' ', '_')}.png",
                            mime="image/png",
                            key="download_stored_chart"
                        )
                    except Exception as e:
                        st.error(f"Error al generar imagen: {e}")

    # Footer
    st.markdown("---")
    st.markdown(f"""
    <div class="footer">
        <h4>🚀 Chat Avanzado con tus Datos - ¡Nuevas Funciones!</h4>
        <p><strong>📊 Sistema de Gráficos Mejorado:</strong> Guarda hasta 4 gráficos con títulos y descripciones personalizables</p>
        <p><strong>🔄 Drag & Drop Avanzado:</strong> Reordena gráficos arrastrando, por posición directa o aleatoriamente</p>
        <p><strong>📱 Layouts Flexibles:</strong> 2x2 Grid • Fila Horizontal • Columna Vertical • 3+1 • Lista Compacta</p>
        <p><strong>💾 Gestión Inteligente:</strong> Editar títulos/descripciones • Vista previa • Exportar PNG • Dashboard persistente</p>
        <p><strong>Stack:</strong> Streamlit • Plotly • Pandas • Groq/OpenAI • Enhanced UX</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()