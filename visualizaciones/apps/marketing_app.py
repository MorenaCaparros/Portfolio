#!/usr/bin/env python3
"""
Marketing Digital Dashboard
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
    page_title="Marketing Digital Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

@st.cache_data
def load_marketing_data():
    """Load marketing dataset"""
    df = pd.read_csv('visualizaciones/datasets/marketing.csv')
    df['fecha'] = pd.to_datetime(df['fecha'])
    df['mes'] = df['fecha'].dt.to_period('M')
    df['ctr'] = (df['clics'] / df['impresiones'] * 100).round(2)
    df['cpa'] = (df['costo'] / df['conversiones']).round(2)
    df['conversion_rate'] = (df['conversiones'] / df['clics'] * 100).round(2)
    return df

def main():
    """Main dashboard function"""

    # Header
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h1 style="color: #B3FF00; font-size: 3rem; margin-bottom: 0.5rem;">📊 Marketing Digital</h1>
        <h3 style="color: #00F5D4;">Dashboard de Performance Publicitaria</h3>
        <p style="color: #A1A1AA;">Análisis de campañas, conversiones y ROI por canal</p>
    </div>
    """, unsafe_allow_html=True)

    # Load data
    try:
        df = load_marketing_data()
        st.success(f"✅ Dataset cargado: {len(df)} registros de campañas desde {df['fecha'].min().strftime('%Y-%m-%d')}")
    except FileNotFoundError:
        st.error("❌ No se encontró el archivo de datos de marketing. Verifica que esté en: visualizaciones/datasets/marketing.csv")
        return

    # Sidebar Controls
    with st.sidebar:
        st.markdown("### 🎯 Filtros de Análisis")

        # Channel selector
        canales_disponibles = ['Todos'] + list(df['canal'].unique())
        canal_seleccionado = st.selectbox(
            "Seleccionar Canal:",
            canales_disponibles,
            help="Filtra métricas por canal publicitario"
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
            min_conversiones = st.number_input(
                "Min. Conversiones:",
                min_value=0,
                max_value=int(df['conversiones'].max()),
                value=0,
                help="Filtrar registros con al menos X conversiones"
            )

        with col2:
            max_cpa = st.number_input(
                "Max. CPA ($):",
                min_value=0.0,
                max_value=float(df['cpa'].max()),
                value=float(df['cpa'].max()),
                step=0.5,
                help="Filtrar registros con CPA menor o igual a este valor"
            )

        # CTR and conversion rate filters
        col1, col2 = st.columns(2)

        with col1:
            min_ctr = st.slider(
                "CTR Mínimo (%):",
                min_value=0.0,
                max_value=float(df['ctr'].max()),
                value=0.0,
                step=0.1,
                help="Filtrar por CTR mínimo"
            )

        with col2:
            min_conversion_rate = st.slider(
                "Conv. Rate Mín. (%):",
                min_value=0.0,
                max_value=float(df['conversion_rate'].max()),
                value=0.0,
                step=0.1,
                help="Filtrar por tasa de conversión mínima"
            )

        # ROI filter
        roi_filter = st.selectbox(
            "Filtro ROI:",
            ["Todos", "Solo Rentables (ROI > 0)", "Alto ROI (ROI > 50%)", "ROI Crítico (ROI < 0)"],
            help="Filtrar campañas por rentabilidad"
        )

        # Campaign performance filter
        performance_filter = st.multiselect(
            "Nivel de Performance:",
            ["Alto", "Medio", "Bajo"],
            default=["Alto", "Medio", "Bajo"],
            help="Filtrar por nivel de performance de campaña"
        )

        st.markdown("---")

        # Power BI Download
        st.markdown("### 📊 Power BI Dashboard")
        st.markdown("""
        <div style="background: rgba(179, 255, 0, 0.1); padding: 1rem; border-radius: 8px; border: 1px solid #B3FF00;">
            <h5 style="color: #B3FF00; margin-bottom: 0.5rem;">Dashboard Completo</h5>
            <p style="color: #A1A1AA; font-size: 0.9rem; margin-bottom: 1rem;">
                Descarga el archivo .pbix con análisis avanzados de marketing digital
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("⬇️ Descargar Marketing.pbix", type="primary"):
            st.info("📂 Archivo Power BI disponible próximamente")

    # Filter data with advanced filters
    df_filtered = df.copy()

    # Basic filters
    if canal_seleccionado != 'Todos':
        df_filtered = df_filtered[df_filtered['canal'] == canal_seleccionado]

    df_filtered = df_filtered[
        (df_filtered['fecha'].dt.date >= fecha_inicio) &
        (df_filtered['fecha'].dt.date <= fecha_fin)
    ]

    # Advanced filters
    df_filtered = df_filtered[df_filtered['conversiones'] >= min_conversiones]
    df_filtered = df_filtered[df_filtered['cpa'] <= max_cpa]
    df_filtered = df_filtered[df_filtered['ctr'] >= min_ctr]
    df_filtered = df_filtered[df_filtered['conversion_rate'] >= min_conversion_rate]

    # ROI filter
    if roi_filter == "Solo Rentables (ROI > 0)":
        df_filtered['roi'] = ((df_filtered['conversiones'] * 50 - df_filtered['costo']) / df_filtered['costo'] * 100)
        df_filtered = df_filtered[df_filtered['roi'] > 0]
    elif roi_filter == "Alto ROI (ROI > 50%)":
        df_filtered['roi'] = ((df_filtered['conversiones'] * 50 - df_filtered['costo']) / df_filtered['costo'] * 100)
        df_filtered = df_filtered[df_filtered['roi'] > 50]
    elif roi_filter == "ROI Crítico (ROI < 0)":
        df_filtered['roi'] = ((df_filtered['conversiones'] * 50 - df_filtered['costo']) / df_filtered['costo'] * 100)
        df_filtered = df_filtered[df_filtered['roi'] < 0]

    # Performance filter
    if performance_filter:
        df_filtered['performance_level'] = pd.cut(
            df_filtered['conversion_rate'],
            bins=[0, df_filtered['conversion_rate'].quantile(0.33), df_filtered['conversion_rate'].quantile(0.67), float('inf')],
            labels=['Bajo', 'Medio', 'Alto']
        )
        df_filtered = df_filtered[df_filtered['performance_level'].isin(performance_filter)]

    if df_filtered.empty:
        st.warning("⚠️ No hay datos para los filtros seleccionados. Intenta ajustar los criterios de filtrado.")
        return

    # KPI Cards
    st.markdown("### 📈 KPIs Principales")

    col1, col2, col3, col4 = st.columns(4)

    total_clics = df_filtered['clics'].sum()
    total_impresiones = df_filtered['impresiones'].sum()
    total_conversiones = df_filtered['conversiones'].sum()
    total_costo = df_filtered['costo'].sum()

    ctr_promedio = (total_clics / total_impresiones * 100) if total_impresiones > 0 else 0
    cpa_promedio = (total_costo / total_conversiones) if total_conversiones > 0 else 0
    conversion_rate = (total_conversiones / total_clics * 100) if total_clics > 0 else 0
    roi = ((total_conversiones * 50 - total_costo) / total_costo * 100) if total_costo > 0 else 0  # Asumiendo $50 por conversión

    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(179, 255, 0, 0.1), rgba(179, 255, 0, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #B3FF00; text-align: center;">
            <h2 style="color: #B3FF00; font-size: 2.5rem; margin-bottom: 0.5rem;">{total_clics:,}</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Clics Totales</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">CTR: {ctr_promedio:.2f}%</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(0, 245, 212, 0.1), rgba(0, 245, 212, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #00F5D4; text-align: center;">
            <h2 style="color: #00F5D4; font-size: 2.5rem; margin-bottom: 0.5rem;">{total_impresiones:,}</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Impresiones</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">Alcance total</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(157, 78, 221, 0.1), rgba(157, 78, 221, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #9D4EDD; text-align: center;">
            <h2 style="color: #9D4EDD; font-size: 2.5rem; margin-bottom: 0.5rem;">{total_conversiones:,}</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Conversiones</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">Rate: {conversion_rate:.2f}%</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        color = "#FF6F3C" if roi > 0 else "#FF1744"
        roi_symbol = "📈" if roi > 0 else "📉"
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(255, 111, 60, 0.1), rgba(255, 111, 60, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid {color}; text-align: center;">
            <h2 style="color: {color}; font-size: 2.5rem; margin-bottom: 0.5rem;">${total_costo:,.0f}</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Inversión Total</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">{roi_symbol} ROI: {roi:.1f}%</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Interactive Analysis Controls
    st.markdown("## 🎛️ Controles de Análisis Interactivo")

    # Quick analysis presets
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        analysis_preset = st.selectbox(
            "🔧 Análisis Rápido:",
            ["Personalizado", "Último Mes", "Último Trimestre", "Mejor Performing Month", "Top 3 Canales"],
            help="Presets de análisis predefinidos"
        )

    with col2:
        month_filter = st.selectbox(
            "📅 Filtro por Mes:",
            ["Todos"] + [f"{month}-2024" for month in ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
                                                      "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]] +
                       [f"{month}-2025" for month in ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
                                                      "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]],
            help="Filtra todos los gráficos por mes específico"
        )

    with col3:
        metric_focus = st.selectbox(
            "🎯 Métrica Principal:",
            ["Conversiones", "ROI", "CTR", "CPA"],
            help="Define la métrica principal para resaltar"
        )

    with col4:
        comparison_mode = st.toggle(
            "📊 Modo Comparación",
            help="Compara períodos o canales lado a lado"
        )

    # Interactive selection state
    if 'selected_channel' not in st.session_state:
        st.session_state.selected_channel = None
    if 'selected_period' not in st.session_state:
        st.session_state.selected_period = None

    # Reset filters button
    col_reset, col_info = st.columns([1, 3])
    with col_reset:
        if st.button("🔄 Resetear Filtros Interactivos"):
            st.session_state.selected_channel = None
            st.session_state.selected_period = None
            st.rerun()

    with col_info:
        if st.session_state.selected_channel or st.session_state.selected_period:
            filters_text = []
            if st.session_state.selected_channel:
                filters_text.append(f"🎯 Canal: {st.session_state.selected_channel}")
            if st.session_state.selected_period:
                filters_text.append(f"📅 Período: {st.session_state.selected_period}")
            st.info(f"🔗 **Filtros interactivos activos:** {' • '.join(filters_text)}")

    # Apply interactive filters
    df_interactive = df_filtered.copy()

    # Month filter application
    if month_filter != "Todos":
        month_name, year = month_filter.split("-")
        month_num = {
            "Enero": 1, "Febrero": 2, "Marzo": 3, "Abril": 4, "Mayo": 5, "Junio": 6,
            "Julio": 7, "Agosto": 8, "Septiembre": 9, "Octubre": 10, "Noviembre": 11, "Diciembre": 12
        }[month_name]
        df_interactive = df_interactive[
            (df_interactive['fecha'].dt.month == month_num) &
            (df_interactive['fecha'].dt.year == int(year))
        ]

    # Analysis preset application
    if analysis_preset == "Último Mes":
        last_month = df_interactive['fecha'].max() - pd.Timedelta(days=30)
        df_interactive = df_interactive[df_interactive['fecha'] >= last_month]
    elif analysis_preset == "Último Trimestre":
        last_quarter = df_interactive['fecha'].max() - pd.Timedelta(days=90)
        df_interactive = df_interactive[df_interactive['fecha'] >= last_quarter]
    elif analysis_preset == "Mejor Performing Month":
        monthly_performance = df_interactive.groupby(df_interactive['fecha'].dt.to_period('M'))['conversion_rate'].mean()
        best_month = monthly_performance.idxmax()
        df_interactive = df_interactive[df_interactive['fecha'].dt.to_period('M') == best_month]
    elif analysis_preset == "Top 3 Canales":
        top_channels = df_interactive.groupby('canal')['conversiones'].sum().nlargest(3).index
        df_interactive = df_interactive[df_interactive['canal'].isin(top_channels)]

    # Apply interactive selections (Power BI style)
    if st.session_state.selected_channel:
        df_interactive = df_interactive[df_interactive['canal'] == st.session_state.selected_channel]

    if st.session_state.selected_period:
        # Parse period and filter accordingly
        if '-' in st.session_state.selected_period:
            year, month = st.session_state.selected_period.split('-')
            df_interactive = df_interactive[
                (df_interactive['fecha'].dt.year == int(year)) &
                (df_interactive['fecha'].dt.month == int(month))
            ]

    # Show applied filters summary
    if not df_interactive.empty:
        applied_filters = []
        if month_filter != "Todos":
            applied_filters.append(f"📅 {month_filter}")
        if analysis_preset != "Personalizado":
            applied_filters.append(f"🔧 {analysis_preset}")

        if applied_filters:
            st.info(f"🎯 **Filtros activos:** {' • '.join(applied_filters)} | **{len(df_interactive):,} registros**")
    else:
        st.warning("⚠️ Los filtros seleccionados no devuelven datos. Ajusta la selección.")
        df_interactive = df_filtered  # Fallback to original data

    # Performance Analysis Section
    st.markdown("## 📊 Análisis de Performance Detallado")

    # Section 1: Tendencias Temporales
    st.markdown("### 📈 1. Evolución Temporal de Métricas Clave")
    st.markdown("""
    <div style="background: rgba(179, 255, 0, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>💡 Insights:</strong> Esta sección muestra la evolución mensual de conversiones y el análisis de tendencias.
            Identifica patrones estacionales, picos de rendimiento y oportunidades de optimización temporal.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Enhanced conversions by month
        monthly_data = df_interactive.groupby(['mes', 'canal']).agg({
            'conversiones': 'sum',
            'costo': 'sum',
            'clics': 'sum',
            'impresiones': 'sum'
        }).reset_index()
        monthly_data['mes'] = monthly_data['mes'].astype(str)
        monthly_data['cpa'] = monthly_data['costo'] / monthly_data['conversiones']
        monthly_data['conversion_rate'] = (monthly_data['conversiones'] / monthly_data['clics'] * 100).round(2)

        if canal_seleccionado == 'Todos':
            fig_conversions = px.area(
                monthly_data,
                x='mes',
                y='conversiones',
                color='canal',
                title='📈 Evolución de Conversiones por Canal',
                color_discrete_sequence=COLOR_PALETTE['chart_colors']
            )
        else:
            monthly_single = monthly_data[monthly_data['canal'] == canal_seleccionado]
            fig_conversions = px.line(
                monthly_single,
                x='mes',
                y='conversiones',
                title=f'📈 Conversiones - {canal_seleccionado}',
                color_discrete_sequence=[COLOR_PALETTE['chart_colors'][0]]
            )
            fig_conversions.update_traces(mode='lines+markers', line=dict(width=4), marker=dict(size=8))

        plotly_theme = get_plotly_theme()
        fig_conversions.update_layout(**plotly_theme['layout'])
        fig_conversions.update_layout(height=400)
        st.plotly_chart(fig_conversions, width='stretch')

        # Analysis text
        total_months = monthly_data['mes'].nunique()
        avg_conversions = monthly_data.groupby('mes')['conversiones'].sum().mean()
        st.info(f"📊 **Promedio mensual:** {avg_conversions:.0f} conversiones")

    with col2:
        # Investment vs Results scatter
        investment_data = df_interactive.groupby('canal').agg({
            'costo': 'sum',
            'conversiones': 'sum',
            'clics': 'sum'
        }).reset_index()
        investment_data['roi'] = ((investment_data['conversiones'] * 50 - investment_data['costo']) / investment_data['costo'] * 100)

        fig_investment = px.scatter(
            investment_data,
            x='costo',
            y='conversiones',
            size='clics',
            color='roi',
            hover_name='canal',
            title='💰 Inversión vs Conversiones por Canal',
            color_continuous_scale=['#FF6F3C', '#9D4EDD', '#00F5D4', '#B3FF00'],
            labels={'costo': 'Inversión ($)', 'conversiones': 'Conversiones'}
        )

        fig_investment.update_layout(**plotly_theme['layout'])
        fig_investment.update_layout(height=400)
        st.plotly_chart(fig_investment, width='stretch')

        best_roi_channel = investment_data.loc[investment_data['roi'].idxmax(), 'canal']
        best_roi_value = investment_data['roi'].max()
        st.success(f"🏆 **Mejor ROI:** {best_roi_channel} ({best_roi_value:.1f}%)")

        # Interactive channel selection
        st.markdown("**🔗 Análisis Interactivo:**")
        col_a, col_b = st.columns(2)

        with col_a:
            if st.button(f"🎯 Analizar {best_roi_channel}", key="select_best_roi"):
                st.session_state.selected_channel = best_roi_channel
                st.rerun()

        with col_b:
            # Channel selector for investment chart
            available_channels = investment_data['canal'].tolist()
            for i, canal in enumerate(available_channels[:2]):  # Show max 2 buttons
                if st.button(f"📊 {canal}", key=f"select_channel_{i}"):
                    st.session_state.selected_channel = canal
                    st.rerun()

    # Section 2: Performance Metrics Analysis
    st.markdown("---")
    st.markdown("### 💡 2. Análisis de Métricas de Eficiencia")
    st.markdown("""
    <div style="background: rgba(0, 245, 212, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>🎯 Objetivo:</strong> Compara la eficiencia de cada canal mediante CPA, CTR y tasas de conversión.
            Identifica los canales más rentables y las oportunidades de optimización de presupuesto.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Enhanced CPA analysis
        cpa_data = df_interactive.groupby('canal').agg({
            'costo': 'sum',
            'conversiones': 'sum'
        }).reset_index()
        cpa_data['cpa'] = cpa_data['costo'] / cpa_data['conversiones']
        cpa_data = cpa_data.sort_values('cpa')

        # Add efficiency category
        cpa_data['eficiencia'] = pd.cut(cpa_data['cpa'],
                                       bins=[0, 8, 12, float('inf')],
                                       labels=['Alta', 'Media', 'Baja'])

        fig_cpa = px.bar(
            cpa_data,
            x='canal',
            y='cpa',
            title='💰 Costo por Adquisición (CPA) por Canal',
            color='eficiencia',
            color_discrete_map={'Alta': '#B3FF00', 'Media': '#00F5D4', 'Baja': '#FF6F3C'},
            text='cpa'
        )

        fig_cpa.update_traces(texttemplate='$%{text:.1f}', textposition='outside')
        fig_cpa.update_layout(**plotly_theme['layout'])
        fig_cpa.update_layout(height=400)
        st.plotly_chart(fig_cpa, width='stretch')

        # CPA insights
        avg_cpa = cpa_data['cpa'].mean()
        best_cpa_channel = cpa_data.iloc[0]['canal']
        best_cpa_value = cpa_data.iloc[0]['cpa']
        st.metric("🎯 CPA Promedio", f"${avg_cpa:.2f}", f"Mejor: {best_cpa_channel} (${best_cpa_value:.2f})")

    with col2:
        # CTR and Conversion Rate comparison
        efficiency_data = df_interactive.groupby('canal').agg({
            'clics': 'sum',
            'impresiones': 'sum',
            'conversiones': 'sum'
        }).reset_index()
        efficiency_data['ctr'] = (efficiency_data['clics'] / efficiency_data['impresiones'] * 100).round(2)
        efficiency_data['conversion_rate'] = (efficiency_data['conversiones'] / efficiency_data['clics'] * 100).round(2)

        fig_efficiency = go.Figure()

        fig_efficiency.add_trace(go.Bar(
            name='CTR (%)',
            x=efficiency_data['canal'],
            y=efficiency_data['ctr'],
            marker_color=COLOR_PALETTE['chart_colors'][0],
            yaxis='y',
            offsetgroup=1
        ))

        fig_efficiency.add_trace(go.Bar(
            name='Conversion Rate (%)',
            x=efficiency_data['canal'],
            y=efficiency_data['conversion_rate'],
            marker_color=COLOR_PALETTE['chart_colors'][1],
            yaxis='y2',
            offsetgroup=2
        ))

        layout_config = plotly_theme['layout'].copy()
        layout_config.update({
            'title': '📊 CTR vs Tasa de Conversión por Canal',
            'xaxis_title': 'Canal',
            'yaxis': dict(title='CTR (%)', side='left'),
            'yaxis2': dict(title='Conversion Rate (%)', side='right', overlaying='y')
        })
        fig_efficiency.update_layout(**layout_config)
        fig_efficiency.update_layout(height=400)
        st.plotly_chart(fig_efficiency, width='stretch')

        # Efficiency insights
        best_ctr_channel = efficiency_data.loc[efficiency_data['ctr'].idxmax(), 'canal']
        best_ctr_value = efficiency_data['ctr'].max()
        st.info(f"🔝 **Mejor CTR:** {best_ctr_channel} ({best_ctr_value:.2f}%)")

    # Section 3: Channel Performance Deep Dive
    st.markdown("---")
    st.markdown("### 🎯 3. Análisis Profundo por Canal")
    st.markdown("""
    <div style="background: rgba(157, 78, 221, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>🔍 Deep Dive:</strong> Analiza el comportamiento detallado de cada canal, incluyendo
            participación de mercado, tendencias temporales y patrones de rendimiento.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Market share analysis
        market_share_data = df_interactive.groupby('canal').agg({
            'clics': 'sum',
            'impresiones': 'sum',
            'costo': 'sum',
            'conversiones': 'sum'
        }).reset_index()

        # Calculate shares
        market_share_data['share_clics'] = (market_share_data['clics'] / market_share_data['clics'].sum() * 100).round(1)
        market_share_data['share_inversión'] = (market_share_data['costo'] / market_share_data['costo'].sum() * 100).round(1)
        market_share_data['share_conversiones'] = (market_share_data['conversiones'] / market_share_data['conversiones'].sum() * 100).round(1)

        fig_market_share = go.Figure()

        fig_market_share.add_trace(go.Bar(
            name='% Clics',
            x=market_share_data['canal'],
            y=market_share_data['share_clics'],
            marker_color=COLOR_PALETTE['chart_colors'][0]
        ))

        fig_market_share.add_trace(go.Bar(
            name='% Inversión',
            x=market_share_data['canal'],
            y=market_share_data['share_inversión'],
            marker_color=COLOR_PALETTE['chart_colors'][1]
        ))

        fig_market_share.add_trace(go.Bar(
            name='% Conversiones',
            x=market_share_data['canal'],
            y=market_share_data['share_conversiones'],
            marker_color=COLOR_PALETTE['chart_colors'][2]
        ))

        layout_config = plotly_theme['layout'].copy()
        layout_config.update({
            'title': '🏆 Participación de Mercado por Canal',
            'xaxis_title': 'Canal',
            'yaxis_title': 'Porcentaje (%)',
            'barmode': 'group'
        })
        fig_market_share.update_layout(**layout_config)
        fig_market_share.update_layout(height=400)
        st.plotly_chart(fig_market_share, width='stretch')

        # Market insights
        dominant_channel = market_share_data.loc[market_share_data['share_conversiones'].idxmax(), 'canal']
        dominant_percentage = market_share_data['share_conversiones'].max()
        st.success(f"🅰️ **Canal Dominante:** {dominant_channel} ({dominant_percentage}% conversiones)")

    with col2:
        # Enhanced heatmap with date selector
        st.markdown("**🔥 Mapa de Calor - Performance Temporal**")

        # Heatmap type selector
        heatmap_view = st.selectbox(
            "Vista del Mapa:",
            ["Mensual", "Semanal", "Diaria"],
            key="heatmap_view",
            help="Selecciona la granularidad temporal"
        )

        # Date range for heatmap
        col_a, col_b = st.columns(2)
        with col_a:
            heatmap_start = st.date_input(
                "Desde:",
                value=df_filtered['fecha'].min().date(),
                key="heatmap_start"
            )
        with col_b:
            heatmap_end = st.date_input(
                "Hasta:",
                value=df_filtered['fecha'].max().date(),
                key="heatmap_end"
            )

        # Filter data for heatmap
        heatmap_df = df_interactive[
            (df_interactive['fecha'].dt.date >= heatmap_start) &
            (df_interactive['fecha'].dt.date <= heatmap_end)
        ].copy()

        if heatmap_view == "Mensual":
            heatmap_df['period'] = heatmap_df['fecha'].dt.to_period('M').astype(str)
            period_performance = heatmap_df.groupby(['period', 'canal']).agg({
                'conversiones': 'sum',
                'clics': 'sum'
            }).reset_index()
            title_suffix = "Mensual"
        elif heatmap_view == "Semanal":
            heatmap_df['period'] = heatmap_df['fecha'].dt.to_period('W').astype(str)
            period_performance = heatmap_df.groupby(['period', 'canal']).agg({
                'conversiones': 'sum',
                'clics': 'sum'
            }).reset_index()
            title_suffix = "Semanal"
        else:  # Diaria
            heatmap_df['period'] = heatmap_df['fecha'].dt.strftime('%m-%d')
            period_performance = heatmap_df.groupby(['period', 'canal']).agg({
                'conversiones': 'sum',
                'clics': 'sum'
            }).reset_index()
            title_suffix = "Diaria"

        # Calculate conversion rate
        period_performance['conversion_rate'] = (
            period_performance['conversiones'] / period_performance['clics'] * 100
        ).round(2)

        # Create pivot for heatmap
        if not period_performance.empty:
            heatmap_data = period_performance.pivot(
                index='period',
                columns='canal',
                values='conversion_rate'
            )
            heatmap_data = heatmap_data.fillna(0)

            # Limit periods if too many (for better visualization)
            if len(heatmap_data) > 30:
                heatmap_data = heatmap_data.tail(30)

            fig_heatmap = px.imshow(
                heatmap_data.T,
                title=f'🔥 Mapa de Calor - CR {title_suffix}',
                color_continuous_scale=[
                    [0, '#1e1e1e'],
                    [0.3, '#FF6F3C'],
                    [0.6, '#9D4EDD'],
                    [0.8, '#00F5D4'],
                    [1, '#B3FF00']
                ],
                aspect='auto',
                text_auto='.1f'
            )

            layout_config = plotly_theme['layout'].copy()
            layout_config.update({
                'height': 350,
                'xaxis_title': 'Período',
                'yaxis_title': 'Canal',
                'xaxis': {'tickangle': 45}
            })
            fig_heatmap.update_layout(**layout_config)
            fig_heatmap.update_traces(textfont_size=8)
            st.plotly_chart(fig_heatmap, width='stretch')

            # Performance insights
            avg_cr = period_performance['conversion_rate'].mean()
            st.metric("📈 CR Promedio", f"{avg_cr:.2f}%")
        else:
            st.warning("⚠️ No hay datos para el rango seleccionado")

    # Section 4: Trending Analysis
    st.markdown("---")
    st.markdown("### 📈 4. Análisis de Tendencias Temporales")
    st.markdown("""
    <div style="background: rgba(255, 111, 60, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>📅 Temporalidad:</strong> Identifica patrones temporales, estacionalidad y momentos óptimos
            para incrementar la inversión publicitaria según el rendimiento histórico.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Conversion rate trend with moving average
        conversion_trend = df_interactive.groupby('fecha').agg({
            'clics': 'sum',
            'conversiones': 'sum',
            'costo': 'sum'
        }).reset_index()
        conversion_trend['conversion_rate'] = (conversion_trend['conversiones'] / conversion_trend['clics'] * 100).round(2)
        conversion_trend['moving_avg'] = conversion_trend['conversion_rate'].rolling(window=7).mean()

        fig_trend = go.Figure()

        fig_trend.add_trace(go.Scatter(
            x=conversion_trend['fecha'],
            y=conversion_trend['conversion_rate'],
            mode='markers',
            name='Conversion Rate Diaria',
            marker=dict(color=COLOR_PALETTE['chart_colors'][1], size=6, opacity=0.6)
        ))

        fig_trend.add_trace(go.Scatter(
            x=conversion_trend['fecha'],
            y=conversion_trend['moving_avg'],
            mode='lines',
            name='Media Móvil (7 días)',
            line=dict(color=COLOR_PALETTE['chart_colors'][0], width=3)
        ))

        layout_config = plotly_theme['layout'].copy()
        layout_config.update({
            'title': '📈 Evolución de Tasa de Conversión con Tendencia',
            'xaxis_title': 'Fecha',
            'yaxis_title': 'Conversion Rate (%)'
        })
        fig_trend.update_layout(**layout_config)
        fig_trend.update_layout(height=400)
        st.plotly_chart(fig_trend, width='stretch')

        # Trend insights
        current_trend = conversion_trend['moving_avg'].iloc[-1] - conversion_trend['moving_avg'].iloc[-8]
        trend_direction = "📈 Creciente" if current_trend > 0 else "📉 Decreciente"
        st.info(f"🔎 **Tendencia Actual:** {trend_direction} ({current_trend:+.2f}%)")

    with col2:
        # Weekly performance pattern
        df_interactive['day_of_week'] = df_interactive['fecha'].dt.dayofweek
        df_interactive['day_name'] = df_interactive['fecha'].dt.strftime('%A')

        weekly_pattern = df_interactive.groupby(['day_name', 'day_of_week']).agg({
            'conversiones': 'sum',
            'clics': 'sum',
            'costo': 'sum'
        }).reset_index().sort_values('day_of_week')

        weekly_pattern['conversion_rate'] = (weekly_pattern['conversiones'] / weekly_pattern['clics'] * 100).round(2)
        weekly_pattern['cpa'] = weekly_pattern['costo'] / weekly_pattern['conversiones']

        fig_weekly = px.line_polar(
            weekly_pattern,
            r='conversion_rate',
            theta='day_name',
            line_close=True,
            title='🗓️ Patrón Semanal - Conversion Rate',
            color_discrete_sequence=[COLOR_PALETTE['chart_colors'][2]]
        )

        fig_weekly.update_layout(**plotly_theme['layout'])
        fig_weekly.update_layout(height=400)
        fig_weekly.update_polars(bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_weekly, width='stretch')

        # Weekly insights
        best_day = weekly_pattern.loc[weekly_pattern['conversion_rate'].idxmax(), 'day_name']
        best_day_cr = weekly_pattern['conversion_rate'].max()
        st.success(f"🏆 **Mejor Día:** {best_day} ({best_day_cr:.2f}% CR)")

    # Section 5: Recommendations & Insights
    st.markdown("---")
    st.markdown("### 📝 5. Recomendaciones Estratégicas")

    # Calculate insights
    channel_performance = df_interactive.groupby('canal').agg({
        'clics': 'sum',
        'impresiones': 'sum',
        'conversiones': 'sum',
        'costo': 'sum'
    }).reset_index()

    channel_performance['ctr'] = (channel_performance['clics'] / channel_performance['impresiones'] * 100).round(2)
    channel_performance['conversion_rate'] = (channel_performance['conversiones'] / channel_performance['clics'] * 100).round(2)
    channel_performance['cpa'] = (channel_performance['costo'] / channel_performance['conversiones']).round(2)
    channel_performance['roi'] = ((channel_performance['conversiones'] * 50 - channel_performance['costo']) / channel_performance['costo'] * 100).round(2)

    # Generate recommendations
    if not channel_performance.empty:
        best_roi_channel = channel_performance.loc[channel_performance['roi'].idxmax()]
        worst_cpa_channel = channel_performance.loc[channel_performance['cpa'].idxmax()]
        best_volume_channel = channel_performance.loc[channel_performance['conversiones'].idxmax()]
    else:
        # Fallback when no data
        best_roi_channel = pd.Series({'canal': 'N/A', 'roi': 0})
        worst_cpa_channel = pd.Series({'canal': 'N/A', 'cpa': 0})
        best_volume_channel = pd.Series({'canal': 'N/A', 'conversiones': 0})

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(179, 255, 0, 0.1), rgba(179, 255, 0, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #B3FF00; height: 200px;">
            <h4 style="color: #B3FF00; margin-bottom: 1rem;">💰 Optimización de Presupuesto</h4>
            <p style="color: #EAEAEA; line-height: 1.6; margin: 0; font-size: 0.9rem;">
                <strong>Aumentar inversión en:</strong><br>
                🎆 {best_roi_channel['canal']}<br>
                <small style="color: #A1A1AA;">ROI: {best_roi_channel['roi']:.1f}%</small><br><br>
                <strong>Revisar estrategia:</strong><br>
                ⚠️ {worst_cpa_channel['canal']}<br>
                <small style="color: #A1A1AA;">CPA: ${worst_cpa_channel['cpa']:.2f}</small>
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(0, 245, 212, 0.1), rgba(0, 245, 212, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #00F5D4; height: 200px;">
            <h4 style="color: #00F5D4; margin-bottom: 1rem;">🎯 Scaling Opportunities</h4>
            <p style="color: #EAEAEA; line-height: 1.6; margin: 0; font-size: 0.9rem;">
                <strong>Mayor volumen:</strong><br>
                📈 {best_volume_channel['canal']}<br>
                <small style="color: #A1A1AA;">{best_volume_channel['conversiones']:.0f} conversiones</small><br><br>
                <strong>Potencial de crecimiento</strong><br>
                🚀 Expandir audiencias similares<br>
                <small style="color: #A1A1AA;">en canales top performer</small>
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        # Calculate weekly trend
        current_week_cr = df_interactive[df_interactive['fecha'] >= df_interactive['fecha'].max() - pd.Timedelta(days=7)]['conversion_rate'].mean()
        previous_week_cr = df_interactive[
            (df_interactive['fecha'] >= df_interactive['fecha'].max() - pd.Timedelta(days=14)) &
            (df_interactive['fecha'] < df_interactive['fecha'].max() - pd.Timedelta(days=7))
        ]['conversion_rate'].mean()
        weekly_change = ((current_week_cr - previous_week_cr) / previous_week_cr * 100) if previous_week_cr > 0 else 0

        trend_color = "#B3FF00" if weekly_change > 0 else "#FF6F3C"
        trend_icon = "📈" if weekly_change > 0 else "📉"

        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(157, 78, 221, 0.1), rgba(157, 78, 221, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #9D4EDD; height: 200px;">
            <h4 style="color: #9D4EDD; margin-bottom: 1rem;">📅 Performance Semanal</h4>
            <p style="color: #EAEAEA; line-height: 1.6; margin: 0; font-size: 0.9rem;">
                <strong>Tendencia actual:</strong><br>
                {trend_icon} <span style="color: {trend_color};">{weekly_change:+.1f}%</span><br>
                <small style="color: #A1A1AA;">vs semana anterior</small><br><br>
                <strong>CR Actual:</strong><br>
                🔴 {current_week_cr:.2f}%<br>
                <small style="color: #A1A1AA;">promedio semanal</small>
            </p>
        </div>
        """, unsafe_allow_html=True)

    # Detailed data table
    st.markdown("---")
    st.markdown("### 📋 6. Datos Detallados por Canal")
    st.markdown("""
    <div style="background: rgba(161, 161, 170, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>📊 Resumen Ejecutivo:</strong> Tabla comparativa con todas las métricas clave por canal.
            Utiliza esta información para tomar decisiones de optimización y reasignación de presupuesto.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Enhanced summary table with more metrics
    summary_data = df_interactive.groupby('canal').agg({
        'clics': 'sum',
        'impresiones': 'sum',
        'conversiones': 'sum',
        'costo': 'sum'
    }).reset_index()

    summary_data['CTR (%)'] = (summary_data['clics'] / summary_data['impresiones'] * 100).round(2)
    summary_data['CR (%)'] = (summary_data['conversiones'] / summary_data['clics'] * 100).round(2)
    summary_data['CPA ($)'] = (summary_data['costo'] / summary_data['conversiones']).round(2)
    summary_data['ROI (%)'] = ((summary_data['conversiones'] * 50 - summary_data['costo']) / summary_data['costo'] * 100).round(2)
    summary_data['Share Conversiones (%)'] = (summary_data['conversiones'] / summary_data['conversiones'].sum() * 100).round(1)

    # Add performance rating
    def get_performance_rating(row):
        score = 0
        if row['ROI (%)'] > 50: score += 2
        elif row['ROI (%)'] > 0: score += 1
        if row['CPA ($)'] < 10: score += 2
        elif row['CPA ($)'] < 15: score += 1
        if row['CTR (%)'] > 2: score += 1
        if row['CR (%)'] > 5: score += 1

        if score >= 5: return "🎆 Excelente"
        elif score >= 3: return "🟢 Bueno"
        elif score >= 2: return "🟡 Regular"
        else: return "🔴 Revisar"

    summary_data['Performance'] = summary_data.apply(get_performance_rating, axis=1)

    # Rename columns for display
    summary_display = summary_data.rename(columns={
        'canal': 'Canal',
        'clics': 'Clics',
        'impresiones': 'Impresiones',
        'conversiones': 'Conversiones',
        'costo': 'Inversión ($)'
    })

    # Reorder columns
    column_order = ['Canal', 'Performance', 'Conversiones', 'Share Conversiones (%)',
                   'CTR (%)', 'CR (%)', 'CPA ($)', 'ROI (%)', 'Inversión ($)', 'Clics', 'Impresiones']
    summary_display = summary_display[column_order]

    st.dataframe(
        summary_display,
        width='stretch',
        hide_index=True,
        column_config={
            'Performance': st.column_config.TextColumn(width="medium"),
            'Inversión ($)': st.column_config.NumberColumn(format="$%.0f"),
            'CPA ($)': st.column_config.NumberColumn(format="$%.2f"),
            'ROI (%)': st.column_config.NumberColumn(format="%.1f%%"),
            'CTR (%)': st.column_config.NumberColumn(format="%.2f%%"),
            'CR (%)': st.column_config.NumberColumn(format="%.2f%%"),
            'Share Conversiones (%)': st.column_config.NumberColumn(format="%.1f%%"),
            'Clics': st.column_config.NumberColumn(format="%d"),
            'Impresiones': st.column_config.NumberColumn(format="%d"),
            'Conversiones': st.column_config.NumberColumn(format="%d")
        }
    )

    # Add export functionality
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        if st.button("📊 Exportar a CSV"):
            csv = summary_display.to_csv(index=False)
            st.download_button(
                label="Descargar CSV",
                data=csv,
                file_name=f"marketing_performance_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )

    with col2:
        total_records = len(df_interactive)
        st.metric("Total Registros", f"{total_records:,}")

    # Enhanced Footer with insights summary
    st.markdown("---")

    # Quick insights summary
    total_investment = df_interactive['costo'].sum()
    total_conversions = df_interactive['conversiones'].sum()
    overall_roi = ((total_conversions * 50 - total_investment) / total_investment * 100) if total_investment > 0 else 0

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("💰 Inversión Total", f"${total_investment:,.0f}")
    with col2:
        st.metric("🎯 Conversiones Totales", f"{total_conversions:,}")
    with col3:
        st.metric("📈 ROI General", f"{overall_roi:.1f}%")
    with col4:
        data_date_range = f"{df_interactive['fecha'].min().strftime('%m/%d')} - {df_interactive['fecha'].max().strftime('%m/%d')}"
        st.metric("📅 Período Analizado", data_date_range)

    st.markdown(f"""
    <div style="text-align: center; margin-top: 2rem;">
        <p style="color: #A1A1AA; font-size: 0.9rem;">
            📊 <strong>Marketing Digital Dashboard</strong> | Morena Caparrós Portfolio<br>
            Dataset: {len(df):,} registros • Stack: Streamlit + Plotly + Pandas<br>
            <small>Actualizado: {datetime.now().strftime('%d/%m/%Y %H:%M')}</small>
        </p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()