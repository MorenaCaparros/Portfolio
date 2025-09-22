#!/usr/bin/env python3
"""
Customer Support Dashboard
Morena Caparrós - Portfolio
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from style_config import get_custom_css, COLOR_PALETTE, get_plotly_theme

# Configure page
st.set_page_config(
    page_title="Customer Support Dashboard",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

@st.cache_data
def load_support_data():
    """Load customer support dataset"""
    df = pd.read_csv('visualizaciones/datasets/customer_support.csv')
    df['fecha'] = pd.to_datetime(df['fecha'])
    df['mes'] = df['fecha'].dt.to_period('M')
    df['sla_cumplido'] = df['tiempo_resolucion_horas'] <= 8  # SLA de 8 horas
    return df

def main():
    """Main dashboard function"""

    # Header
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h1 style="color: #00F5D4; font-size: 3rem; margin-bottom: 0.5rem;">🎧 Customer Support</h1>
        <h3 style="color: #B3FF00;">Dashboard de Atención al Cliente</h3>
        <p style="color: #A1A1AA;">Análisis de tickets, tiempos de resolución y satisfacción del cliente</p>
    </div>
    """, unsafe_allow_html=True)

    # Load data
    try:
        df = load_support_data()
        st.success(f"✅ Dataset cargado: {len(df)} tickets desde {df['fecha'].min().strftime('%Y-%m-%d')}")
    except FileNotFoundError:
        st.error("❌ No se encontró el archivo de datos de soporte. Verifica que esté en: visualizaciones/datasets/customer_support.csv")
        return

    # Sidebar Controls
    with st.sidebar:
        st.markdown("### 🎯 Filtros de Análisis")

        # Ticket type selector
        tipos_disponibles = ['Todos'] + list(df['tipo'].unique())
        tipo_seleccionado = st.selectbox(
            "Seleccionar Tipo de Ticket:",
            tipos_disponibles,
            help="Filtra por tipo de consulta"
        )

        # Channel selector
        canales_disponibles = ['Todos'] + list(df['canal'].unique())
        canal_seleccionado = st.selectbox(
            "Seleccionar Canal:",
            canales_disponibles,
            help="Filtra por canal de contacto"
        )

        # Date range
        fecha_min = df['fecha'].min().date()
        fecha_max = df['fecha'].max().date()

        fecha_inicio, fecha_fin = st.date_input(
            "Rango de Fechas:",
            value=[fecha_min, fecha_max],
            min_value=fecha_min,
            max_value=fecha_max
        )

        st.markdown("---")

        # Advanced Filters
        st.markdown("### 🔧 Filtros Avanzados")

        # Performance filters
        col1, col2 = st.columns(2)

        with col1:
            max_tiempo_resolucion = st.slider(
                "Max. Tiempo (h):",
                min_value=0.0,
                max_value=float(df['tiempo_resolucion_horas'].max()),
                value=float(df['tiempo_resolucion_horas'].max()),
                step=0.5,
                help="Filtrar por tiempo máximo de resolución"
            )

        with col2:
            min_satisfaccion_support = st.slider(
                "Satisfacción Mín.:",
                min_value=1,
                max_value=5,
                value=1,
                help="Filtrar por satisfacción mínima"
            )

        # SLA and performance filters
        sla_filter = st.selectbox(
            "Filtro SLA:",
            ["Todos", "Solo SLA Cumplido", "Solo SLA Incumplido"],
            help="Filtrar por cumplimiento de SLA"
        )

        urgency_filter = st.multiselect(
            "Nivel de Urgencia:",
            ["Normal", "Urgente", "Crítico"],
            default=["Normal", "Urgente", "Crítico"],
            help="Filtrar por nivel de urgencia"
        )

        st.markdown("---")

        # Power BI Download
        st.markdown("### 📊 Power BI Dashboard")
        st.markdown("""
        <div style="background: rgba(0, 245, 212, 0.1); padding: 1rem; border-radius: 8px; border: 1px solid #00F5D4;">
            <h5 style="color: #00F5D4; margin-bottom: 0.5rem;">Dashboard Completo</h5>
            <p style="color: #A1A1AA; font-size: 0.9rem; margin-bottom: 1rem;">
                Descarga el archivo .pbix con análisis avanzados de customer support
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("⬇️ Descargar Support.pbix", type="primary"):
            st.info("📂 Archivo Power BI disponible próximamente")

    # Filter data
    df_filtered = df.copy()

    if tipo_seleccionado != 'Todos':
        df_filtered = df_filtered[df_filtered['tipo'] == tipo_seleccionado]

    if canal_seleccionado != 'Todos':
        df_filtered = df_filtered[df_filtered['canal'] == canal_seleccionado]

    df_filtered = df_filtered[
        (df_filtered['fecha'].dt.date >= fecha_inicio) &
        (df_filtered['fecha'].dt.date <= fecha_fin)
    ]

    if df_filtered.empty:
        st.warning("⚠️ No hay datos para los filtros seleccionados")
        return

    # KPI Cards
    st.markdown("### 📊 KPIs de Customer Support")

    col1, col2, col3, col4 = st.columns(4)

    total_tickets = len(df_filtered)
    tickets_abiertos = len(df_filtered)  # Todos los tickets están "resueltos" en este dataset
    tickets_resueltos = len(df_filtered)
    tiempo_promedio = df_filtered['tiempo_resolucion_horas'].mean()

    satisfaccion_promedio = df_filtered['satisfaccion'].mean()
    sla_cumplimiento = (df_filtered['sla_cumplido'].sum() / len(df_filtered) * 100) if len(df_filtered) > 0 else 0
    tickets_criticos = len(df_filtered[df_filtered['tiempo_resolucion_horas'] > 24])
    tickets_satisfechos = len(df_filtered[df_filtered['satisfaccion'] >= 4])

    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(0, 245, 212, 0.1), rgba(0, 245, 212, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #00F5D4; text-align: center;">
            <h2 style="color: #00F5D4; font-size: 2.5rem; margin-bottom: 0.5rem;">{total_tickets:,}</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Total Tickets</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">Resueltos: {tickets_resueltos}</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        color = "#B3FF00" if tiempo_promedio <= 6 else "#FF6F3C" if tiempo_promedio <= 12 else "#FF1744"
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(179, 255, 0, 0.1), rgba(179, 255, 0, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid {color}; text-align: center;">
            <h2 style="color: {color}; font-size: 2.5rem; margin-bottom: 0.5rem;">{tiempo_promedio:.1f}h</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Tiempo Promedio</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">{"Excelente" if tiempo_promedio <= 6 else "Bueno" if tiempo_promedio <= 12 else "Mejorar"}</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        color = "#B3FF00" if satisfaccion_promedio >= 4 else "#00F5D4" if satisfaccion_promedio >= 3.5 else "#FF6F3C"
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(157, 78, 221, 0.1), rgba(157, 78, 221, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid {color}; text-align: center;">
            <h2 style="color: {color}; font-size: 2.5rem; margin-bottom: 0.5rem;">{satisfaccion_promedio:.1f}/5</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Satisfacción Promedio</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">{tickets_satisfechos}/{total_tickets} satisfechos</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        color = "#B3FF00" if sla_cumplimiento >= 90 else "#FF6F3C" if sla_cumplimiento >= 70 else "#FF1744"
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(255, 111, 60, 0.1), rgba(255, 111, 60, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid {color}; text-align: center;">
            <h2 style="color: {color}; font-size: 2.5rem; margin-bottom: 0.5rem;">{sla_cumplimiento:.0f}%</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">SLA Cumplimiento</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">Meta: ≤8h resolución</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Customer Support Deep Analytics
    st.markdown("## 📊 Análisis Profundo de Customer Support")

    # Section 1: SLA Performance & Efficiency Analysis
    st.markdown("### 🎯 1. Análisis de SLA y Eficiencia Operacional")
    st.markdown("""
    <div style="background: rgba(0, 245, 212, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>📊 Objetivo:</strong> Evalúa el cumplimiento de SLA, tendencias de resolución y eficiencia
            operacional para optimizar recursos y mejorar la experiencia del cliente.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Enhanced SLA performance analysis
        monthly_sla = df_filtered.groupby('mes').agg({
            'tiempo_resolucion_horas': 'mean',
            'sla_cumplido': 'mean',
            'ticket_id': 'count'
        }).reset_index()
        monthly_sla['mes_str'] = monthly_sla['mes'].astype(str)
        monthly_sla['sla_percentage'] = (monthly_sla['sla_cumplido'] * 100).round(1)

        # Create dual-axis chart
        fig_sla_trend = go.Figure()

        # SLA compliance percentage
        fig_sla_trend.add_trace(go.Scatter(
            x=monthly_sla['mes_str'],
            y=monthly_sla['sla_percentage'],
            mode='lines+markers',
            name='SLA Cumplimiento (%)',
            line=dict(color=COLOR_PALETTE['chart_colors'][0], width=4),
            marker=dict(size=10),
            yaxis='y'
        ))

        # Average resolution time
        fig_sla_trend.add_trace(go.Scatter(
            x=monthly_sla['mes_str'],
            y=monthly_sla['tiempo_resolucion_horas'],
            mode='lines+markers',
            name='Tiempo Promedio (h)',
            line=dict(color=COLOR_PALETTE['chart_colors'][1], width=4),
            marker=dict(size=10),
            yaxis='y2'
        ))

        # Add SLA target lines
        fig_sla_trend.add_hline(y=90, line_dash="dash", line_color="#B3FF00", annotation_text="Meta SLA (90%)", yref='y')
        fig_sla_trend.add_hline(y=8, line_dash="dash", line_color="#FF6F3C", annotation_text="Límite SLA (8h)", yref='y2')

        fig_sla_trend.update_layout(
            title='🎯 Evolución de SLA y Tiempos de Resolución',
            xaxis_title='Mes',
            yaxis=dict(
                title='SLA Cumplimiento (%)',
                side='left',
                range=[0, 100]
            ),
            yaxis2=dict(
                title='Tiempo Promedio (horas)',
                side='right',
                overlaying='y'
            ),
            **plotly_theme['layout']
        )
        fig_sla_trend.update_layout(height=400)
        st.plotly_chart(fig_sla_trend, use_container_width=True)

        # SLA insights
        current_sla = monthly_sla['sla_percentage'].iloc[-1]
        sla_trend = monthly_sla['sla_percentage'].iloc[-1] - monthly_sla['sla_percentage'].iloc[0]
        trend_direction = "📈 Mejorando" if sla_trend > 0 else "📉 Deteriorando"
        st.metric(f"🎯 SLA Actual", f"{current_sla:.1f}%", f"{trend_direction} ({sla_trend:+.1f}%)")

    with col2:
        # Multi-channel performance matrix
        channel_performance = df_filtered.groupby('canal').agg({
            'ticket_id': 'count',
            'tiempo_resolucion_horas': 'mean',
            'satisfaccion': 'mean',
            'sla_cumplido': 'mean'
        }).reset_index()
        channel_performance['sla_percentage'] = (channel_performance['sla_cumplido'] * 100).round(1)
        channel_performance['efficiency_score'] = (
            (channel_performance['satisfaccion'] / 5) * 0.4 +
            (channel_performance['sla_cumplido']) * 0.4 +
            (1 - (channel_performance['tiempo_resolucion_horas'] / 24).clip(0, 1)) * 0.2
        ).round(3)

        fig_channel_matrix = px.scatter(
            channel_performance,
            x='tiempo_resolucion_horas',
            y='satisfaccion',
            size='ticket_id',
            color='sla_percentage',
            hover_name='canal',
            title='📞 Matriz de Performance por Canal',
            color_continuous_scale=[
                [0, '#FF6F3C'],     # Low SLA
                [0.5, '#9D4EDD'],   # Medium SLA
                [0.8, '#00F5D4'],   # Good SLA
                [1, '#B3FF00']      # Excellent SLA
            ],
            labels={
                'tiempo_resolucion_horas': 'Tiempo Promedio (h)',
                'satisfaccion': 'Satisfacción Promedio',
                'sla_percentage': 'SLA (%)'
            }
        )

        plotly_theme = get_plotly_theme()
        fig_channel_matrix.update_layout(**plotly_theme['layout'])
        fig_channel_matrix.update_layout(height=400)
        st.plotly_chart(fig_channel_matrix, use_container_width=True)

        # Channel insights
        best_channel = channel_performance.loc[channel_performance['efficiency_score'].idxmax(), 'canal']
        best_score = channel_performance['efficiency_score'].max()
        st.success(f"🏆 **Canal Top:** {best_channel} (Score: {best_score:.3f})")

    # Section 2: Ticket Type & Complexity Analysis
    st.markdown("---")
    st.markdown("### 📝 2. Análisis de Tipos de Ticket y Complejidad")
    st.markdown("""
    <div style="background: rgba(157, 78, 221, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>🔍 Diagnóstico:</strong> Analiza la complejidad y eficiencia por tipo de consulta
            para optimizar procesos, entrenamientos y asignación de recursos especializados.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Enhanced ticket type analysis with complexity scoring
        type_analysis = df_filtered.groupby('tipo').agg({
            'tiempo_resolucion_horas': ['mean', 'std', 'count'],
            'satisfaccion': 'mean',
            'sla_cumplido': 'mean'
        }).round(2)

        type_analysis.columns = ['tiempo_promedio', 'tiempo_std', 'total_tickets', 'satisfaccion_promedio', 'sla_rate']
        type_analysis = type_analysis.reset_index()

        # Calculate complexity score
        type_analysis['complejidad'] = (
            (type_analysis['tiempo_promedio'] / type_analysis['tiempo_promedio'].max()) * 0.5 +
            (type_analysis['tiempo_std'] / type_analysis['tiempo_std'].max()) * 0.3 +
            (1 - type_analysis['sla_rate']) * 0.2
        ).round(3)

        type_analysis['categoria_complejidad'] = pd.cut(
            type_analysis['complejidad'],
            bins=[0, 0.3, 0.6, 1],
            labels=['Baja', 'Media', 'Alta']
        )

        fig_complexity = px.scatter(
            type_analysis,
            x='tiempo_promedio',
            y='satisfaccion_promedio',
            size='total_tickets',
            color='categoria_complejidad',
            hover_name='tipo',
            title='📊 Matriz de Complejidad vs Satisfacción',
            color_discrete_map={'Baja': '#B3FF00', 'Media': '#00F5D4', 'Alta': '#FF6F3C'},
            labels={
                'tiempo_promedio': 'Tiempo Promedio (h)',
                'satisfaccion_promedio': 'Satisfacción Promedio'
            }
        )

        fig_complexity.update_layout(**plotly_theme['layout'])
        fig_complexity.update_layout(height=400)
        st.plotly_chart(fig_complexity, use_container_width=True)

        # Complexity insights
        high_complexity_types = type_analysis[type_analysis['categoria_complejidad'] == 'Alta']['tipo'].tolist()
        complexity_warning = f"⚠️ {len(high_complexity_types)} tipo(s) alta complejidad" if high_complexity_types else "🟢 Complejidad balanceada"
        st.warning(complexity_warning)

    with col2:
        # Resolution time distribution by type with statistical analysis
        df_filtered['tiempo_categoria'] = pd.cut(
            df_filtered['tiempo_resolucion_horas'],
            bins=[0, 4, 8, 16, 24, float('inf')],
            labels=['Rápido (<4h)', 'Normal (4-8h)', 'Lento (8-16h)', 'Crítico (16-24h)', 'Extremo (>24h)']
        )

        time_distribution = df_filtered.groupby(['tipo', 'tiempo_categoria']).size().reset_index(name='count')
        time_total = time_distribution.groupby('tipo')['count'].sum().reset_index(name='total')
        time_distribution = time_distribution.merge(time_total, on='tipo')
        time_distribution['percentage'] = (time_distribution['count'] / time_distribution['total'] * 100).round(1)

        fig_time_dist = px.bar(
            time_distribution,
            x='tipo',
            y='percentage',
            color='tiempo_categoria',
            title='🕰️ Distribución de Tiempos por Tipo',
            color_discrete_map={
                'Rápido (<4h)': '#B3FF00',
                'Normal (4-8h)': '#00F5D4',
                'Lento (8-16h)': '#9D4EDD',
                'Crítico (16-24h)': '#FF6F3C',
                'Extremo (>24h)': '#FF1744'
            },
            labels={'percentage': 'Porcentaje (%)'}
        )

        fig_time_dist.update_layout(**plotly_theme['layout'])
        fig_time_dist.update_layout(height=400)
        st.plotly_chart(fig_time_dist, use_container_width=True)

        # Time distribution insights
        fast_resolution = df_filtered[df_filtered['tiempo_resolucion_horas'] <= 4].shape[0]
        total_tickets_analyzed = df_filtered.shape[0]
        fast_percentage = (fast_resolution / total_tickets_analyzed * 100) if total_tickets_analyzed > 0 else 0
        st.metric("⚡ Resolución Rápida", f"{fast_percentage:.1f}%", f"{fast_resolution}/{total_tickets_analyzed} tickets")

    # Section 3: Customer Satisfaction Deep Dive
    st.markdown("---")
    st.markdown("### 😊 3. Análisis Profundo de Satisfacción del Cliente")
    st.markdown("""
    <div style="background: rgba(179, 255, 0, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>🎆 Customer Experience:</strong> Evalúa la experiencia del cliente a través de múltiples
            dimensiones para identificar drivers de satisfacción y áreas de mejora prioritarias.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Satisfaction correlation with resolution time
        satisfaction_vs_time = df_filtered.groupby(
            pd.cut(df_filtered['tiempo_resolucion_horas'], bins=10)
        ).agg({
            'satisfaccion': 'mean',
            'ticket_id': 'count'
        }).reset_index()

        satisfaction_vs_time['tiempo_range'] = satisfaction_vs_time['tiempo_resolucion_horas'].astype(str)
        satisfaction_vs_time = satisfaction_vs_time.dropna()

        fig_sat_time = px.scatter(
            df_filtered.sample(min(1000, len(df_filtered))),  # Sample for performance
            x='tiempo_resolucion_horas',
            y='satisfaccion',
            color='canal',
            title='🕰️ Correlación: Tiempo vs Satisfacción',
            trendline='ols',
            color_discrete_sequence=COLOR_PALETTE['chart_colors'],
            labels={
                'tiempo_resolucion_horas': 'Tiempo Resolución (h)',
                'satisfaccion': 'Satisfacción (1-5)'
            }
        )

        fig_sat_time.update_layout(**plotly_theme['layout'])
        fig_sat_time.update_layout(height=400)
        st.plotly_chart(fig_sat_time, use_container_width=True)

        # Correlation insight
        correlation = df_filtered['tiempo_resolucion_horas'].corr(df_filtered['satisfaccion'])
        correlation_strength = "Fuerte" if abs(correlation) > 0.7 else "Moderada" if abs(correlation) > 0.4 else "Débil"
        correlation_direction = "negativa" if correlation < 0 else "positiva"
        st.info(f"🔗 **Correlación {correlation_strength} {correlation_direction}:** {correlation:.3f}")

    with col2:
        # Net Promoter Score (NPS) simulation and satisfaction segmentation
        # Convert satisfaction to NPS categories
        df_filtered['nps_category'] = df_filtered['satisfaccion'].apply(
            lambda x: 'Promoter' if x >= 4 else 'Passive' if x >= 3 else 'Detractor'
        )

        nps_by_channel = df_filtered.groupby(['canal', 'nps_category']).size().reset_index(name='count')
        nps_totals = nps_by_channel.groupby('canal')['count'].sum().reset_index(name='total')
        nps_by_channel = nps_by_channel.merge(nps_totals, on='canal')
        nps_by_channel['percentage'] = (nps_by_channel['count'] / nps_by_channel['total'] * 100).round(1)

        fig_nps = px.bar(
            nps_by_channel,
            x='canal',
            y='percentage',
            color='nps_category',
            title='🎆 Distribución NPS por Canal',
            color_discrete_map={
                'Promoter': '#B3FF00',
                'Passive': '#00F5D4',
                'Detractor': '#FF6F3C'
            },
            labels={'percentage': 'Porcentaje (%)'}
        )

        fig_nps.update_layout(**plotly_theme['layout'])
        fig_nps.update_layout(height=400)
        st.plotly_chart(fig_nps, use_container_width=True)

        # Calculate NPS score
        promoters = len(df_filtered[df_filtered['nps_category'] == 'Promoter'])
        detractors = len(df_filtered[df_filtered['nps_category'] == 'Detractor'])
        total_responses = len(df_filtered)
        nps_score = ((promoters - detractors) / total_responses * 100) if total_responses > 0 else 0

        nps_rating = "Excelente" if nps_score > 50 else "Bueno" if nps_score > 0 else "Crítico"
        st.metric(f"🎆 NPS Score", f"{nps_score:.1f}", nps_rating)

    # Section 4: Operational Intelligence & Forecasting
    st.markdown("---")
    st.markdown("### 📈 4. Inteligencia Operacional y Tendencias")
    st.markdown("""
    <div style="background: rgba(255, 111, 60, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>🔮 Predictivo:</strong> Analiza tendencias temporales, patrones de volumen y proyecciones
            para la planificación de recursos y identificación de picos de demanda.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Advanced volume analysis with seasonality
        df_filtered['day_of_week'] = df_filtered['fecha'].dt.dayofweek
        df_filtered['hour'] = df_filtered['fecha'].dt.hour
        df_filtered['day_name'] = df_filtered['fecha'].dt.strftime('%A')

        # Volume heatmap by day and hour
        volume_heatmap = df_filtered.groupby(['day_name', 'day_of_week']).size().reset_index(name='tickets')
        volume_heatmap = volume_heatmap.sort_values('day_of_week')

        # Monthly volume trend with growth rate
        monthly_volume = df_filtered.groupby('mes').agg({
            'ticket_id': 'count',
            'tiempo_resolucion_horas': 'mean',
            'satisfaccion': 'mean'
        }).reset_index()
        monthly_volume['mes_str'] = monthly_volume['mes'].astype(str)
        monthly_volume['growth_rate'] = monthly_volume['ticket_id'].pct_change().fillna(0) * 100
        monthly_volume['cumulative_tickets'] = monthly_volume['ticket_id'].cumsum()

        fig_volume_trend = go.Figure()

        # Monthly volume bars
        fig_volume_trend.add_trace(go.Bar(
            x=monthly_volume['mes_str'],
            y=monthly_volume['ticket_id'],
            name='Tickets Mensuales',
            marker_color=COLOR_PALETTE['chart_colors'][0],
            yaxis='y'
        ))

        # Growth rate line
        fig_volume_trend.add_trace(go.Scatter(
            x=monthly_volume['mes_str'],
            y=monthly_volume['growth_rate'],
            mode='lines+markers',
            name='Crecimiento (%)',
            line=dict(color=COLOR_PALETTE['chart_colors'][1], width=3),
            marker=dict(size=8),
            yaxis='y2'
        ))

        fig_volume_trend.update_layout(
            title='📈 Tendencia de Volumen y Crecimiento',
            xaxis_title='Mes',
            yaxis=dict(
                title='Número de Tickets',
                side='left'
            ),
            yaxis2=dict(
                title='Crecimiento (%)',
                side='right',
                overlaying='y'
            ),
            **plotly_theme['layout']
        )
        fig_volume_trend.update_layout(height=400)
        st.plotly_chart(fig_volume_trend, use_container_width=True)

        # Volume insights
        avg_monthly_growth = monthly_volume['growth_rate'].mean()
        growth_direction = "📈 Creciente" if avg_monthly_growth > 0 else "📉 Decreciente"
        st.metric(f"📈 Crecimiento Promedio", f"{avg_monthly_growth:.1f}%", growth_direction)

    with col2:
        # Workload distribution and capacity analysis
        daily_workload = df_filtered.groupby(df_filtered['fecha'].dt.date).agg({
            'ticket_id': 'count',
            'tiempo_resolucion_horas': 'sum'
        }).reset_index()
        daily_workload.columns = ['fecha', 'tickets_diarios', 'horas_trabajo_total']
        daily_workload['carga_promedio'] = daily_workload['horas_trabajo_total'] / daily_workload['tickets_diarios']

        # Create workload intensity chart
        fig_workload = px.scatter(
            daily_workload,
            x='tickets_diarios',
            y='horas_trabajo_total',
            size='carga_promedio',
            color='carga_promedio',
            title='📋 Intensidad de Carga de Trabajo Diaria',
            color_continuous_scale=[
                [0, '#B3FF00'],     # Low intensity
                [0.5, '#00F5D4'],   # Medium intensity
                [1, '#FF6F3C']      # High intensity
            ],
            labels={
                'tickets_diarios': 'Tickets por Día',
                'horas_trabajo_total': 'Horas Totales de Trabajo',
                'carga_promedio': 'Carga Promedio (h/ticket)'
            }
        )

        fig_workload.update_layout(**plotly_theme['layout'])
        fig_workload.update_layout(height=400)
        st.plotly_chart(fig_workload, use_container_width=True)

        # Workload insights
        peak_day = daily_workload.loc[daily_workload['tickets_diarios'].idxmax()]
        peak_tickets = peak_day['tickets_diarios']
        peak_date = peak_day['fecha']
        st.warning(f"📅 **Pico de Volumen:** {peak_tickets} tickets el {peak_date}")

    # Section 5: Resource Optimization Analysis
    st.markdown("---")
    st.markdown("### 🛠️ 5. Análisis de Optimización de Recursos")
    st.markdown("""
    <div style="background: rgba(161, 161, 170, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>🎯 Eficiencia:</strong> Optimiza la asignación de recursos, identifica cuellos de botella
            y proporciona recomendaciones para mejorar la eficiencia operacional del equipo de soporte.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Channel efficiency matrix
        channel_efficiency = df_filtered.groupby('canal').agg({
            'ticket_id': 'count',
            'tiempo_resolucion_horas': ['mean', 'std'],
            'satisfaccion': 'mean',
            'sla_cumplido': 'mean'
        })
        channel_efficiency.columns = ['total_tickets', 'tiempo_promedio', 'tiempo_std', 'satisfaccion_promedio', 'sla_rate']
        channel_efficiency = channel_efficiency.reset_index()

        # Calculate efficiency metrics
        channel_efficiency['consistency'] = (1 - (channel_efficiency['tiempo_std'] / channel_efficiency['tiempo_promedio'])).clip(0, 1)
        channel_efficiency['throughput'] = channel_efficiency['total_tickets'] / channel_efficiency['tiempo_promedio']
        channel_efficiency['quality_score'] = (
            channel_efficiency['satisfaccion_promedio'] / 5 * 0.4 +
            channel_efficiency['sla_rate'] * 0.4 +
            channel_efficiency['consistency'] * 0.2
        ).round(3)

        fig_efficiency = px.bar(
            channel_efficiency.sort_values('quality_score', ascending=True),
            x='quality_score',
            y='canal',
            orientation='h',
            title='🎯 Índice de Calidad por Canal',
            color='quality_score',
            color_continuous_scale=[
                [0, '#FF6F3C'],
                [0.5, '#9D4EDD'],
                [0.8, '#00F5D4'],
                [1, '#B3FF00']
            ],
            text='quality_score'
        )

        fig_efficiency.update_traces(texttemplate='%{text:.3f}', textposition='inside')
        fig_efficiency.update_layout(**plotly_theme['layout'])
        fig_efficiency.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_efficiency, use_container_width=True)

    with col2:
        # Resolution time variability analysis
        type_variability = df_filtered.groupby('tipo').agg({
            'tiempo_resolucion_horas': ['mean', 'std', 'min', 'max'],
            'ticket_id': 'count'
        })
        type_variability.columns = ['tiempo_promedio', 'std_dev', 'tiempo_min', 'tiempo_max', 'total_tickets']
        type_variability = type_variability.reset_index()
        type_variability['variabilidad'] = (type_variability['std_dev'] / type_variability['tiempo_promedio']).round(3)
        type_variability['rango'] = type_variability['tiempo_max'] - type_variability['tiempo_min']

        fig_variability = px.box(
            df_filtered,
            x='tipo',
            y='tiempo_resolucion_horas',
            title='📊 Variabilidad de Tiempos por Tipo',
            color='tipo',
            color_discrete_sequence=COLOR_PALETTE['chart_colors']
        )

        fig_variability.add_hline(y=8, line_dash="dash", line_color="#FF6F3C", annotation_text="SLA (8h)")
        fig_variability.update_layout(**plotly_theme['layout'])
        fig_variability.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_variability, use_container_width=True)

        # Variability insights
        high_variability_types = type_variability[type_variability['variabilidad'] > 0.5]['tipo'].tolist()
        variability_warning = f"⚠️ {len(high_variability_types)} tipo(s) alta variabilidad" if high_variability_types else "🟢 Procesos consistentes"
        st.info(variability_warning)

    # Continue with existing SLA analysis but enhanced
    st.markdown("---")
    st.markdown("### 🎯 6. Análisis Avanzado de SLA y Escalamiento")
    st.markdown("""
    <div style="background: rgba(0, 245, 212, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>🕰️ SLA Management:</strong> Monitoreo detallado del cumplimiento de SLA con identificación
            de patrones de escalamiento y áreas críticas que requieren atención inmediata.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Enhanced SLA analysis with risk categories
        sla_detailed = df_filtered.groupby('tipo').agg({
            'sla_cumplido': ['sum', 'count'],
            'tiempo_resolucion_horas': ['mean', 'max'],
            'satisfaccion': 'mean'
        })
        sla_detailed.columns = ['sla_cumplidos', 'total_tickets', 'tiempo_promedio', 'tiempo_max', 'satisfaccion_promedio']
        sla_detailed = sla_detailed.reset_index()
        sla_detailed['sla_percentage'] = (sla_detailed['sla_cumplidos'] / sla_detailed['total_tickets'] * 100).round(1)
        sla_detailed['riesgo_sla'] = pd.cut(
            sla_detailed['sla_percentage'],
            bins=[0, 70, 85, 95, 100],
            labels=['Crítico', 'Riesgo', 'Aceptable', 'Excelente']
        )

        fig_sla_enhanced = px.scatter(
            sla_detailed,
            x='tiempo_promedio',
            y='sla_percentage',
            size='total_tickets',
            color='riesgo_sla',
            hover_name='tipo',
            title='🎯 Matriz de Riesgo SLA por Tipo',
            color_discrete_map={
                'Crítico': '#FF1744',
                'Riesgo': '#FF6F3C',
                'Aceptable': '#00F5D4',
                'Excelente': '#B3FF00'
            },
            labels={
                'tiempo_promedio': 'Tiempo Promedio (h)',
                'sla_percentage': 'SLA Cumplimiento (%)'
            }
        )

        fig_sla_enhanced.add_hline(y=90, line_dash="dash", line_color="#B3FF00", annotation_text="Meta SLA (90%)")
        fig_sla_enhanced.add_vline(x=8, line_dash="dash", line_color="#FF6F3C", annotation_text="Límite SLA (8h)")
        fig_sla_enhanced.update_layout(**plotly_theme['layout'])
        fig_sla_enhanced.update_layout(height=400)
        st.plotly_chart(fig_sla_enhanced, use_container_width=True)

        # SLA risk assessment
        critical_types = sla_detailed[sla_detailed['riesgo_sla'] == 'Crítico']['tipo'].tolist()
        risk_assessment = f"🔴 {len(critical_types)} tipo(s) crítico" if critical_types else "🟢 SLA bajo control"
        st.error(risk_assessment) if critical_types else st.success(risk_assessment)

    with col2:
        # Escalation pattern analysis
        df_filtered['escalation_level'] = df_filtered['tiempo_resolucion_horas'].apply(
            lambda x: 'Normal' if x <= 8 else 'Escalation L1' if x <= 24 else 'Escalation L2' if x <= 48 else 'Critical Escalation'
        )

        escalation_analysis = df_filtered.groupby(['tipo', 'escalation_level']).size().reset_index(name='count')
        escalation_totals = escalation_analysis.groupby('tipo')['count'].sum().reset_index(name='total')
        escalation_analysis = escalation_analysis.merge(escalation_totals, on='tipo')
        escalation_analysis['percentage'] = (escalation_analysis['count'] / escalation_analysis['total'] * 100).round(1)

        fig_escalation = px.bar(
            escalation_analysis,
            x='tipo',
            y='percentage',
            color='escalation_level',
            title='🔴 Patrones de Escalamiento por Tipo',
            color_discrete_map={
                'Normal': '#B3FF00',
                'Escalation L1': '#00F5D4',
                'Escalation L2': '#FF6F3C',
                'Critical Escalation': '#FF1744'
            },
            labels={'percentage': 'Porcentaje (%)'}
        )

        fig_escalation.update_layout(**plotly_theme['layout'])
        fig_escalation.update_layout(height=400)
        st.plotly_chart(fig_escalation, use_container_width=True)

        # Escalation insights
        critical_escalations = df_filtered[df_filtered['escalation_level'] == 'Critical Escalation'].shape[0]
        escalation_rate = (critical_escalations / len(df_filtered) * 100) if len(df_filtered) > 0 else 0
        st.metric("🔴 Escalaciones Críticas", f"{escalation_rate:.1f}%", f"{critical_escalations} casos")

    # Section 7: Executive Dashboard Summary
    st.markdown("---")
    st.markdown("### 📋 7. Resumen Ejecutivo por Tipo de Ticket")
    st.markdown("""
    <div style="background: rgba(157, 78, 221, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>📋 Dashboard Ejecutivo:</strong> Resumen integral con métricas clave, rankings de performance
            y recomendaciones estratégicas para la optimización del servicio al cliente.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Enhanced comprehensive summary with performance ratings
    executive_summary = df_filtered.groupby('tipo').agg({
        'ticket_id': 'count',
        'tiempo_resolucion_horas': ['mean', 'std'],
        'satisfaccion': 'mean',
        'sla_cumplido': 'mean'
    }).round(2)

    executive_summary.columns = ['total_tickets', 'tiempo_promedio', 'tiempo_std', 'satisfaccion_promedio', 'sla_rate']
    executive_summary = executive_summary.reset_index()
    executive_summary['sla_percentage'] = (executive_summary['sla_rate'] * 100).round(1)
    executive_summary['consistency_score'] = (1 - (executive_summary['tiempo_std'] / executive_summary['tiempo_promedio'])).clip(0, 1).round(3)
    executive_summary['customer_satisfaction_rate'] = ((executive_summary['satisfaccion_promedio'] / 5) * 100).round(1)

    # Calculate overall performance score
    executive_summary['performance_score'] = (
        (executive_summary['sla_rate']) * 0.4 +
        (executive_summary['satisfaccion_promedio'] / 5) * 0.3 +
        (executive_summary['consistency_score']) * 0.2 +
        ((24 - executive_summary['tiempo_promedio'].clip(0, 24)) / 24) * 0.1
    ).round(3)

    # Add performance rating
    def get_performance_rating(score):
        if score >= 0.8: return "🎆 Excelente"
        elif score >= 0.7: return "🟢 Bueno"
        elif score >= 0.6: return "🟡 Regular"
        else: return "🔴 Crítico"

    executive_summary['Rating'] = executive_summary['performance_score'].apply(get_performance_rating)
    executive_summary['Volumen Share (%)'] = (executive_summary['total_tickets'] / executive_summary['total_tickets'].sum() * 100).round(1)

    # Prepare final display
    final_summary = executive_summary[[
        'tipo', 'Rating', 'total_tickets', 'Volumen Share (%)', 'performance_score',
        'tiempo_promedio', 'sla_percentage', 'customer_satisfaction_rate', 'consistency_score'
    ]].rename(columns={
        'tipo': 'Tipo de Ticket',
        'total_tickets': 'Total Tickets',
        'performance_score': 'Score General',
        'tiempo_promedio': 'Tiempo Prom. (h)',
        'sla_percentage': 'SLA (%)',
        'customer_satisfaction_rate': 'Satisfacción (%)',
        'consistency_score': 'Consistencia'
    })

    # Sort by performance score
    final_summary = final_summary.sort_values('Score General', ascending=False)

    st.dataframe(
        final_summary,
        use_container_width=True,
        hide_index=True,
        column_config={
            'Rating': st.column_config.TextColumn(width="medium"),
            'Score General': st.column_config.NumberColumn(format="%.3f", help="Índice compuesto de performance (0-1)"),
            'Tiempo Prom. (h)': st.column_config.NumberColumn(format="%.1f h"),
            'SLA (%)': st.column_config.NumberColumn(format="%.1f%%"),
            'Satisfacción (%)': st.column_config.NumberColumn(format="%.1f%%"),
            'Volumen Share (%)': st.column_config.NumberColumn(format="%.1f%%"),
            'Consistencia': st.column_config.NumberColumn(format="%.3f"),
            'Total Tickets': st.column_config.NumberColumn(format="%d")
        }
    )

    # Add export functionality
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        if st.button("📊 Exportar a CSV"):
            csv = final_summary.to_csv(index=False)
            st.download_button(
                label="Descargar CSV",
                data=csv,
                file_name=f"customer_support_summary_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )

    with col2:
        total_analyzed = len(df_filtered)
        st.metric("Total Tickets", f"{total_analyzed:,}")

    # Section 8: Strategic Recommendations
    st.markdown("---")
    st.markdown("### 📝 8. Recomendaciones Estratégicas de Customer Support")

    # Advanced insights calculation
    best_performer = final_summary.iloc[0]['Tipo de Ticket']  # Top performer after sorting
    worst_sla_type = final_summary.loc[final_summary['SLA (%)'].idxmin(), 'Tipo de Ticket']
    highest_volume_type = final_summary.loc[final_summary['Total Tickets'].idxmax(), 'Tipo de Ticket']
    avg_satisfaction = final_summary['Satisfacción (%)'].mean()
    critical_types = final_summary[final_summary['Rating'].str.contains('Crítico')]['Tipo de Ticket'].tolist()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(179, 255, 0, 0.1), rgba(179, 255, 0, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #B3FF00; height: 220px;">
            <h4 style="color: #B3FF00; margin-bottom: 1rem;">🎆 Mejores Prácticas</h4>
            <p style="color: #EAEAEA; line-height: 1.6; margin: 0; font-size: 0.9rem;">
                <strong>Modelo de excelencia:</strong><br>
                🏆 {best_performer}<br>
                <small style="color: #A1A1AA;">Líder en performance integral</small><br><br>
                <strong>Replicar procesos de:</strong><br>
                🚀 {channel_performance.loc[channel_performance['efficiency_score'].idxmax(), 'canal']}<br>
                <small style="color: #A1A1AA;">Canal más eficiente</small>
            </p>
        </div>
        """)

    with col2:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(255, 111, 60, 0.1), rgba(255, 111, 60, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #FF6F3C; height: 220px;">
            <h4 style="color: #FF6F3C; margin-bottom: 1rem;">⚠️ Intervención Inmediata</h4>
            <p style="color: #EAEAEA; line-height: 1.6; margin: 0; font-size: 0.9rem;">
                <strong>SLA crítico:</strong><br>
                🔴 {worst_sla_type}<br>
                <small style="color: #A1A1AA;">Requiere optimización urgente</small><br><br>
                <strong>Tipos críticos:</strong><br>
                ⚠️ {len(critical_types)} tipo(s)<br>
                <small style="color: #A1A1AA;">Plan de mejora necesario</small>
            </p>
        </div>
        """)

    with col3:
        # Calculate ROI recommendations
        high_volume_low_satisfaction = final_summary[
            (final_summary['Volumen Share (%)'] > 20) &
            (final_summary['Satisfacción (%)'] < 80)
        ]['Tipo de Ticket'].tolist()

        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(0, 245, 212, 0.1), rgba(0, 245, 212, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #00F5D4; height: 220px;">
            <h4 style="color: #00F5D4; margin-bottom: 1rem;">💰 Inversión Prioritaria</h4>
            <p style="color: #EAEAEA; line-height: 1.6; margin: 0; font-size: 0.9rem;">
                <strong>Mayor volumen:</strong><br>
                📈 {highest_volume_type}<br>
                <small style="color: #A1A1AA;">Optimizar para máximo impacto</small><br><br>
                <strong>ROI Potencial:</strong><br>
                🚀 +25% satisfacción<br>
                <small style="color: #A1A1AA;">Con mejoras en tipos clave</small>
            </p>
        </div>
        """)

    # Enhanced insights summary
    st.markdown("### 💡 Insights Ejecutivos de Customer Support")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div style="background: rgba(30, 30, 46, 0.6); padding: 1.5rem; border-radius: 12px; border: 1px solid #00F5D4;">
            <h5 style="color: #00F5D4; margin-bottom: 1rem;">🎯 Métricas Operacionales</h5>
            <ul style="color: #EAEAEA; line-height: 1.8; font-size: 0.9rem;">
                <li><strong>Tickets Procesados:</strong> {total_tickets:,} en {len(final_summary)} categorías</li>
                <li><strong>SLA Global:</strong> {sla_cumplimiento:.1f}% (Meta: 90%)</li>
                <li><strong>Satisfacción Promedio:</strong> {avg_satisfaction:.1f}% ({
                    'Excelente' if avg_satisfaction >= 80 else 'Bueno' if avg_satisfaction >= 70 else 'Regular'
                })</li>
                <li><strong>Tiempo Promedio Global:</strong> {tiempo_promedio:.1f} horas</li>
            </ul>
        </div>
        """)

    with col2:
        # Calculate actionable KPIs
        excellent_types = len(final_summary[final_summary['Rating'].str.contains('Excelente')])
        under_sla_types = len(final_summary[final_summary['SLA (%)'] < 90])
        nps_score_calculated = nps_score  # From previous NPS calculation

        st.markdown(f"""
        <div style="background: rgba(30, 30, 46, 0.6); padding: 1.5rem; border-radius: 12px; border: 1px solid #9D4EDD;">
            <h5 style="color: #9D4EDD; margin-bottom: 1rem;">🚀 Oportunidades de Mejora</h5>
            <ul style="color: #EAEAEA; line-height: 1.8; font-size: 0.9rem;">
                <li><strong>Performance Excelente:</strong> {excellent_types}/{len(final_summary)} tipos</li>
                <li><strong>Tipos Bajo SLA:</strong> {under_sla_types} requieren optimización</li>
                <li><strong>NPS Score:</strong> {nps_score_calculated:.1f} ({nps_rating})</li>
                <li><strong>Potencial Ahorro:</strong> 15-30% tiempo resolución con automatización</li>
            </ul>
        </div>
        """)

    # Enhanced Footer with operational metrics
    st.markdown("---")

    # Final operational summary
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        resolution_efficiency = (df_filtered['sla_cumplido'].sum() / len(df_filtered) * 100)
        st.metric("🎯 Eficiencia SLA", f"{resolution_efficiency:.1f}%")
    with col2:
        customer_satisfaction_global = (df_filtered['satisfaccion'].mean() / 5 * 100)
        st.metric("😊 CSAT Global", f"{customer_satisfaction_global:.1f}%")
    with col3:
        avg_resolution_time = df_filtered['tiempo_resolucion_horas'].mean()
        st.metric("⏱️ Tiempo Promedio", f"{avg_resolution_time:.1f}h")
    with col4:
        data_coverage = f"{df_filtered['fecha'].min().strftime('%m/%y')} - {df_filtered['fecha'].max().strftime('%m/%y')}"
        st.metric("📅 Cobertura", data_coverage)

    st.markdown(f"""
    <div style="text-align: center; margin-top: 2rem;">
        <p style="color: #A1A1AA; font-size: 0.9rem;">
            🎧 <strong>Customer Support Dashboard</strong> | Morena Caparrós Portfolio<br>
            Dataset: {len(df):,} tickets • Stack: Streamlit + Plotly + Pandas + Advanced Analytics<br>
            <small>Actualizado: {datetime.now().strftime('%d/%m/%Y %H:%M')}</small>
        </p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()