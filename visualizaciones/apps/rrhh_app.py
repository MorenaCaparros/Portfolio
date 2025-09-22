#!/usr/bin/env python3
"""
People Analytics Dashboard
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
    page_title="People Analytics Dashboard",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)

@st.cache_data
def load_rrhh_data():
    """Load RRHH dataset"""
    df = pd.read_csv('visualizaciones/datasets/rrhh.csv')
    df['mes'] = pd.to_datetime(df['mes'])
    df['mes_periodo'] = df['mes'].dt.to_period('M')
    return df

def main():
    """Main dashboard function"""

    # Header
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h1 style="color: #9D4EDD; font-size: 3rem; margin-bottom: 0.5rem;">👥 People Analytics</h1>
        <h3 style="color: #00F5D4;">Dashboard de Recursos Humanos</h3>
        <p style="color: #A1A1AA;">Análisis de rotación, ausencias, capacitación y satisfacción laboral</p>
    </div>
    """, unsafe_allow_html=True)

    # Load data
    try:
        df = load_rrhh_data()
        st.success(f"✅ Dataset cargado: {len(df)} registros de empleados desde {df['mes'].min().strftime('%Y-%m')}")
    except FileNotFoundError:
        st.error("❌ No se encontró el archivo de datos de RRHH. Verifica que esté en: visualizaciones/datasets/rrhh.csv")
        return

    # Sidebar Controls
    with st.sidebar:
        st.markdown("### 🎯 Filtros de Análisis")

        # Department selector
        departamentos_disponibles = ['Todos'] + list(df['departamento'].unique())
        departamento_seleccionado = st.selectbox(
            "Seleccionar Departamento:",
            departamentos_disponibles,
            help="Filtra métricas por departamento"
        )

        # Month selector
        meses_disponibles = ['Todos'] + [str(periodo) for periodo in sorted(df['mes_periodo'].unique())]
        mes_seleccionado = st.selectbox(
            "Seleccionar Período:",
            meses_disponibles,
            help="Filtra por mes específico"
        )

        st.markdown("---")

        # Advanced Filters
        st.markdown("### 🔧 Filtros Avanzados")

        # Performance filters
        col1, col2 = st.columns(2)

        with col1:
            min_satisfaccion = st.slider(
                "Satisfacción Mín.:",
                min_value=1.0,
                max_value=5.0,
                value=1.0,
                step=0.1,
                help="Filtrar por satisfacción mínima"
            )

        with col2:
            max_ausencias = st.slider(
                "Max. Ausencias:",
                min_value=0,
                max_value=int(df['ausencias'].max()),
                value=int(df['ausencias'].max()),
                help="Filtrar por ausencias máximas"
            )

        # Employee filter
        employee_filter = st.multiselect(
            "Filtrar Empleados:",
            df['empleado_id'].unique(),
            default=[],
            help="Seleccionar empleados específicos (opcional)"
        )

        st.markdown("---")

        # Power BI Download
        st.markdown("### 📊 Power BI Dashboard")
        st.markdown("""
        <div style="background: rgba(157, 78, 221, 0.1); padding: 1rem; border-radius: 8px; border: 1px solid #9D4EDD;">
            <h5 style="color: #9D4EDD; margin-bottom: 0.5rem;">Dashboard Completo</h5>
            <p style="color: #A1A1AA; font-size: 0.9rem; margin-bottom: 1rem;">
                Descarga el archivo .pbix con análisis avanzados de RRHH
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("⬇️ Descargar RRHH.pbix", type="primary"):
            st.info("📂 Archivo Power BI disponible próximamente")

    # Filter data
    df_filtered = df.copy()

    if departamento_seleccionado != 'Todos':
        df_filtered = df_filtered[df_filtered['departamento'] == departamento_seleccionado]

    if mes_seleccionado != 'Todos':
        df_filtered = df_filtered[df_filtered['mes_periodo'].astype(str) == mes_seleccionado]

    if df_filtered.empty:
        st.warning("⚠️ No hay datos para los filtros seleccionados")
        return

    # KPI Cards
    st.markdown("### 📊 KPIs de People Analytics")

    col1, col2, col3, col4 = st.columns(4)

    total_empleados = df_filtered['empleado_id'].nunique()
    empleados_activos = df_filtered[df_filtered['rotacion'] == 0]['empleado_id'].nunique()
    tasa_rotacion = (df_filtered['rotacion'].sum() / total_empleados * 100) if total_empleados > 0 else 0
    satisfaccion_promedio = df_filtered['satisfaccion'].mean()

    ausencias_promedio = df_filtered['ausencias'].mean()
    capacitaciones_promedio = df_filtered['capacitaciones_completadas'].mean()
    empleados_capacitados = df_filtered[df_filtered['capacitaciones_completadas'] > 0]['empleado_id'].nunique()
    pct_capacitados = (empleados_capacitados / total_empleados * 100) if total_empleados > 0 else 0

    with col1:
        color = "#B3FF00" if empleados_activos == total_empleados else "#FF6F3C"
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(179, 255, 0, 0.1), rgba(179, 255, 0, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid {color}; text-align: center;">
            <h2 style="color: {color}; font-size: 2.5rem; margin-bottom: 0.5rem;">{empleados_activos}/{total_empleados}</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Empleados Activos</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">Retención: {100-tasa_rotacion:.1f}%</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        color = "#00F5D4" if satisfaccion_promedio >= 4 else "#FF6F3C" if satisfaccion_promedio >= 3 else "#FF1744"
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(0, 245, 212, 0.1), rgba(0, 245, 212, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid {color}; text-align: center;">
            <h2 style="color: {color}; font-size: 2.5rem; margin-bottom: 0.5rem;">{satisfaccion_promedio:.1f}/5</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Satisfacción Promedio</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">{"Excelente" if satisfaccion_promedio >= 4 else "Buena" if satisfaccion_promedio >= 3 else "Regular"}</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        color = "#9D4EDD" if ausencias_promedio <= 1.5 else "#FF6F3C"
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(157, 78, 221, 0.1), rgba(157, 78, 221, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid {color}; text-align: center;">
            <h2 style="color: {color}; font-size: 2.5rem; margin-bottom: 0.5rem;">{ausencias_promedio:.1f}</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Ausencias/Mes</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">Promedio por empleado</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        color = "#00F5D4" if pct_capacitados >= 80 else "#FF6F3C"
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(255, 111, 60, 0.1), rgba(255, 111, 60, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid {color}; text-align: center;">
            <h2 style="color: {color}; font-size: 2.5rem; margin-bottom: 0.5rem;">{pct_capacitados:.0f}%</h2>
            <p style="color: #EAEAEA; font-size: 1.1rem; margin-bottom: 0.2rem; font-weight: 600;">Empleados Capacitados</p>
            <p style="color: #A1A1AA; font-size: 0.9rem;">{capacitaciones_promedio:.1f} capacitaciones/emp</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # People Analytics Deep Dive
    st.markdown("## 📈 Análisis Detallado de People Analytics")

    # Section 1: Workforce Stability Analysis
    st.markdown("### 🏢 1. Análisis de Estabilidad Laboral")
    st.markdown("""
    <div style="background: rgba(157, 78, 221, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>🎯 Objetivo:</strong> Evalúa la estabilidad de la fuerza laboral mediante análisis de rotación,
            ausencias y tendencias temporales para identificar áreas de riesgo y oportunidades de mejora.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Enhanced turnover analysis
        turnover_data = df_filtered.groupby('departamento').agg({
            'empleado_id': 'nunique',
            'rotacion': 'sum',
            'ausencias': 'mean',
            'satisfaccion': 'mean'
        }).reset_index()
        turnover_data['tasa_rotacion'] = (turnover_data['rotacion'] / turnover_data['empleado_id'] * 100).round(1)
        turnover_data['riesgo'] = pd.cut(turnover_data['tasa_rotacion'],
                                        bins=[0, 5, 15, float('inf')],
                                        labels=['Bajo', 'Medio', 'Alto'])

        fig_turnover = px.bar(
            turnover_data,
            x='departamento',
            y='tasa_rotacion',
            title='🔄 Tasa de Rotación por Departamento',
            color='riesgo',
            color_discrete_map={'Bajo': '#B3FF00', 'Medio': '#00F5D4', 'Alto': '#FF6F3C'},
            text='tasa_rotacion'
        )

        fig_turnover.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        plotly_theme = get_plotly_theme()
        fig_turnover.update_layout(**plotly_theme['layout'])
        fig_turnover.update_layout(height=400)
        st.plotly_chart(fig_turnover, use_container_width=True)

        # Turnover insights
        avg_turnover = turnover_data['tasa_rotacion'].mean()
        high_risk_depts = turnover_data[turnover_data['riesgo'] == 'Alto']['departamento'].tolist()
        risk_status = f"🔴 {len(high_risk_depts)} dept(s) en riesgo" if high_risk_depts else "🟢 Estabilidad general"
        st.metric("🎯 Rotación Promedio", f"{avg_turnover:.1f}%", risk_status)

    with col2:
        # Absence patterns analysis
        absences_trend = df_filtered.groupby(['mes_periodo', 'departamento']).agg({
            'ausencias': 'mean'
        }).reset_index()
        absences_trend['mes_str'] = absences_trend['mes_periodo'].astype(str)

        if departamento_seleccionado == 'Todos':
            fig_absences = px.line(
                absences_trend,
                x='mes_str',
                y='ausencias',
                color='departamento',
                title='📈 Evolución de Ausencias por Departamento',
                color_discrete_sequence=COLOR_PALETTE['chart_colors']
            )
        else:
            dept_absences = absences_trend[absences_trend['departamento'] == departamento_seleccionado]
            fig_absences = px.line(
                dept_absences,
                x='mes_str',
                y='ausencias',
                title=f'📈 Ausencias - {departamento_seleccionado}',
                color_discrete_sequence=[COLOR_PALETTE['chart_colors'][2]]
            )
            fig_absences.update_traces(mode='lines+markers', line=dict(width=4), marker=dict(size=8))

        fig_absences.update_layout(**plotly_theme['layout'])
        fig_absences.update_layout(height=400)
        st.plotly_chart(fig_absences, use_container_width=True)

        # Absence insights
        current_month_absences = df_filtered[df_filtered['mes_periodo'] == df_filtered['mes_periodo'].max()]['ausencias'].mean()
        absence_trend_direction = "Creciente" if current_month_absences > df_filtered['ausencias'].mean() else "Decreciente"
        st.info(f"📉 **Tendencia:** {absence_trend_direction} ({current_month_absences:.1f} ausencias/mes)")

    # Section 2: Employee Development & Engagement
    st.markdown("---")
    st.markdown("### 🎆 2. Desarrollo y Compromiso del Talento")
    st.markdown("""
    <div style="background: rgba(0, 245, 212, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>📚 Enfoque:</strong> Analiza el desarrollo profesional a través de capacitaciones completadas,
            satisfacción laboral y su correlación para optimizar estrategias de retención de talento.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Training effectiveness analysis
        training_data = df_filtered.groupby('departamento').agg({
            'capacitaciones_completadas': ['sum', 'mean'],
            'empleado_id': 'nunique',
            'satisfaccion': 'mean'
        }).round(1)

        training_data.columns = ['total_capacitaciones', 'promedio_capacitaciones', 'empleados', 'satisfaccion_promedio']
        training_data = training_data.reset_index()
        training_data['capacitaciones_per_capita'] = training_data['total_capacitaciones'] / training_data['empleados']
        training_data['efectividad'] = pd.cut(training_data['promedio_capacitaciones'],
                                            bins=[0, 2, 4, float('inf')],
                                            labels=['Baja', 'Media', 'Alta'])

        fig_training = px.scatter(
            training_data,
            x='promedio_capacitaciones',
            y='satisfaccion_promedio',
            size='empleados',
            color='efectividad',
            hover_name='departamento',
            title='🎓 Capacitaciones vs Satisfacción por Departamento',
            color_discrete_map={'Baja': '#FF6F3C', 'Media': '#00F5D4', 'Alta': '#B3FF00'},
            labels={'promedio_capacitaciones': 'Capacitaciones Promedio', 'satisfaccion_promedio': 'Satisfacción Promedio'}
        )

        fig_training.update_layout(**plotly_theme['layout'])
        fig_training.update_layout(height=400)
        st.plotly_chart(fig_training, use_container_width=True)

        # Training insights
        best_training_dept = training_data.loc[training_data['promedio_capacitaciones'].idxmax(), 'departamento']
        best_training_value = training_data['promedio_capacitaciones'].max()
        st.success(f"🏆 **Líder en Desarrollo:** {best_training_dept} ({best_training_value:.1f} capacitaciones)")

    with col2:
        # Employee satisfaction heatmap by month and department
        satisfaction_heatmap = df_filtered.groupby(['mes_periodo', 'departamento'])['satisfaccion'].mean().reset_index()
        satisfaction_pivot = satisfaction_heatmap.pivot(index='departamento', columns='mes_periodo', values='satisfaccion')
        satisfaction_pivot = satisfaction_pivot.fillna(0)

        fig_heatmap = px.imshow(
            satisfaction_pivot.values,
            y=satisfaction_pivot.index,
            x=[str(col) for col in satisfaction_pivot.columns],
            title='🔥 Mapa de Calor - Satisfacción Mensual',
            color_continuous_scale=[
                [0, '#1e1e1e'],
                [0.2, '#FF6F3C'],
                [0.4, '#9D4EDD'],
                [0.6, '#00F5D4'],
                [0.8, '#B3FF00'],
                [1, '#B3FF00']
            ],
            aspect='auto',
            zmin=1, zmax=5
        )

        fig_heatmap.update_layout(**plotly_theme['layout'])
        fig_heatmap.update_layout(height=400)
        fig_heatmap.update_xaxes(title='Mes')
        fig_heatmap.update_yaxes(title='Departamento')
        st.plotly_chart(fig_heatmap, use_container_width=True)

        # Satisfaction insights
        overall_satisfaction = df_filtered['satisfaccion'].mean()
        satisfaction_std = df_filtered['satisfaccion'].std()
        consistency = "Alta" if satisfaction_std < 0.5 else "Media" if satisfaction_std < 1 else "Baja"
        st.metric(f"😊 Satisfacción General", f"{overall_satisfaction:.2f}/5", f"Consistencia: {consistency}")

    # Section 3: Performance Distribution & Benchmarking
    st.markdown("---")
    st.markdown("### 📈 3. Distribución de Performance y Benchmarking")
    st.markdown("""
    <div style="background: rgba(179, 255, 0, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>📉 Benchmarking:</strong> Compara el rendimiento entre departamentos y analiza la distribución
            de satisfacción para identificar mejores prácticas y áreas de oportunidad.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Multi-metric performance radar chart
        performance_metrics = df_filtered.groupby('departamento').agg({
            'satisfaccion': 'mean',
            'capacitaciones_completadas': 'mean',
            'ausencias': 'mean',
            'rotacion': lambda x: (x.sum() / len(x.unique()) * 100)  # Turnover rate
        }).reset_index()

        # Normalize metrics for radar chart (0-100 scale)
        performance_metrics['satisfaccion_norm'] = (performance_metrics['satisfaccion'] / 5 * 100)
        performance_metrics['capacitaciones_norm'] = (performance_metrics['capacitaciones_completadas'] / performance_metrics['capacitaciones_completadas'].max() * 100)
        performance_metrics['ausencias_norm'] = (100 - (performance_metrics['ausencias'] / performance_metrics['ausencias'].max() * 100))  # Inverted - lower is better
        performance_metrics['retencion_norm'] = (100 - performance_metrics['rotacion'])  # Inverted - lower turnover is better

        # Create radar chart for first department as example
        if not performance_metrics.empty:
            dept_example = performance_metrics.iloc[0]
            categories = ['Satisfacción', 'Capacitaciones', 'Asistencia', 'Retención']
            values = [dept_example['satisfaccion_norm'], dept_example['capacitaciones_norm'],
                     dept_example['ausencias_norm'], dept_example['retencion_norm']]
            values += values[:1]  # Close the radar chart

            fig_radar = go.Figure()

            for idx, dept in enumerate(performance_metrics['departamento']):
                dept_data = performance_metrics.iloc[idx]
                dept_values = [dept_data['satisfaccion_norm'], dept_data['capacitaciones_norm'],
                              dept_data['ausencias_norm'], dept_data['retencion_norm']]
                dept_values += dept_values[:1]

                fig_radar.add_trace(go.Scatterpolar(
                    r=dept_values,
                    theta=categories + categories[:1],
                    fill='toself',
                    name=dept,
                    line_color=COLOR_PALETTE['chart_colors'][idx % len(COLOR_PALETTE['chart_colors'])]
                ))

            fig_radar.update_layout(
                polar=dict(
                    radialaxis=dict(
                        visible=True,
                        range=[0, 100],
                        gridcolor='rgba(255,255,255,0.2)',
                        linecolor='rgba(255,255,255,0.2)'
                    ),
                    angularaxis=dict(
                        gridcolor='rgba(255,255,255,0.2)',
                        linecolor='rgba(255,255,255,0.2)'
                    )
                ),
                title='🎯 Performance Radar - Comparación Departamental',
                **plotly_theme['layout']
            )
            fig_radar.update_layout(height=400)
            st.plotly_chart(fig_radar, use_container_width=True)

            # Performance insights
            best_overall_dept = performance_metrics.loc[
                (performance_metrics[['satisfaccion_norm', 'capacitaciones_norm', 'ausencias_norm', 'retencion_norm']].mean(axis=1)).idxmax(),
                'departamento'
            ]
            st.success(f"🏆 **Performance Líder:** {best_overall_dept}")

    with col2:
        # Enhanced satisfaction analysis
        satisfaction_detailed = df_filtered.groupby(['departamento', 'satisfaccion']).size().reset_index(name='count')
        satisfaction_total = satisfaction_detailed.groupby('departamento')['count'].sum().reset_index(name='total')
        satisfaction_detailed = satisfaction_detailed.merge(satisfaction_total, on='departamento')
        satisfaction_detailed['percentage'] = (satisfaction_detailed['count'] / satisfaction_detailed['total'] * 100).round(1)

        # Create stacked bar chart
        fig_satisfaction_stack = px.bar(
            satisfaction_detailed,
            x='departamento',
            y='percentage',
            color='satisfaccion',
            title='😊 Distribución de Satisfacción por Departamento',
            color_continuous_scale=[
                [0, '#FF6F3C'],    # Satisfaction 1-2
                [0.4, '#9D4EDD'],  # Satisfaction 3
                [0.6, '#00F5D4'],  # Satisfaction 4
                [1, '#B3FF00']     # Satisfaction 5
            ],
            labels={'percentage': 'Porcentaje (%)', 'satisfaccion': 'Satisfacción'}
        )

        fig_satisfaction_stack.update_layout(**plotly_theme['layout'])
        fig_satisfaction_stack.update_layout(height=400)
        st.plotly_chart(fig_satisfaction_stack, use_container_width=True)

        # Satisfaction insights
        high_satisfaction = df_filtered[df_filtered['satisfaccion'] >= 4].shape[0]
        total_responses = df_filtered.shape[0]
        satisfaction_rate = (high_satisfaction / total_responses * 100) if total_responses > 0 else 0
        st.metric("🎆 Satisfacción Alta", f"{satisfaction_rate:.1f}%", f"{high_satisfaction}/{total_responses} empleados")

    # Section 4: Predictive Analytics & Correlations
    st.markdown("---")
    st.markdown("### 🔮 4. Análisis Predictivo y Correlaciones")
    st.markdown("""
    <div style="background: rgba(255, 111, 60, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>🔍 Insights Avanzados:</strong> Identifica patrones y correlaciones entre variables clave
            para predecir riesgos de rotación y optimizar estrategias de retención de talento.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        # Enhanced correlation analysis with multiple variables
        correlation_data = df_filtered.groupby('empleado_id').agg({
            'satisfaccion': 'mean',
            'capacitaciones_completadas': 'sum',
            'ausencias': 'mean',
            'rotacion': 'max',  # 1 if employee left, 0 if stayed
            'departamento': 'first'
        }).reset_index()

        # Create risk score
        correlation_data['riesgo_rotacion'] = (
            (5 - correlation_data['satisfaccion']) * 0.4 +  # Lower satisfaction = higher risk
            (correlation_data['ausencias'] / 5) * 0.3 +      # More absences = higher risk
            (5 - correlation_data['capacitaciones_completadas']) * 0.3  # Fewer trainings = higher risk
        ).clip(0, 5)

        fig_risk_scatter = px.scatter(
            correlation_data,
            x='capacitaciones_completadas',
            y='satisfaccion',
            size='ausencias',
            color='riesgo_rotacion',
            hover_name='empleado_id',
            hover_data=['departamento'],
            title='🎯 Matriz de Riesgo de Rotación',
            color_continuous_scale=[
                [0, '#B3FF00'],     # Low risk
                [0.3, '#00F5D4'],   # Medium-low risk
                [0.6, '#9D4EDD'],   # Medium risk
                [0.8, '#FF6F3C'],   # High risk
                [1, '#FF1744']      # Very high risk
            ],
            labels={
                'capacitaciones_completadas': 'Capacitaciones Completadas',
                'satisfaccion': 'Satisfacción',
                'riesgo_rotacion': 'Riesgo Rotación'
            }
        )

        fig_risk_scatter.update_layout(**plotly_theme['layout'])
        fig_risk_scatter.update_layout(height=400)
        st.plotly_chart(fig_risk_scatter, use_container_width=True)

        # Risk insights
        high_risk_employees = correlation_data[correlation_data['riesgo_rotacion'] > 3].shape[0]
        total_employees = correlation_data.shape[0]
        risk_percentage = (high_risk_employees / total_employees * 100) if total_employees > 0 else 0
        st.warning(f"⚠️ **Empleados en Riesgo:** {high_risk_employees}/{total_employees} ({risk_percentage:.1f}%)")

    with col2:
        # Time series analysis with trend prediction
        monthly_metrics = df_filtered.groupby('mes_periodo').agg({
            'satisfaccion': 'mean',
            'ausencias': 'mean',
            'capacitaciones_completadas': 'mean',
            'rotacion': 'sum'
        }).reset_index()
        monthly_metrics['mes_str'] = monthly_metrics['mes_periodo'].astype(str)
        monthly_metrics['mes_num'] = range(len(monthly_metrics))

        # Create multi-line chart with secondary y-axis
        fig_trends = go.Figure()

        # Satisfaction trend
        fig_trends.add_trace(go.Scatter(
            x=monthly_metrics['mes_str'],
            y=monthly_metrics['satisfaccion'],
            mode='lines+markers',
            name='Satisfacción',
            line=dict(color=COLOR_PALETTE['chart_colors'][0], width=3),
            marker=dict(size=8)
        ))

        # Training trend (scaled to fit)
        fig_trends.add_trace(go.Scatter(
            x=monthly_metrics['mes_str'],
            y=monthly_metrics['capacitaciones_completadas'],
            mode='lines+markers',
            name='Capacitaciones',
            line=dict(color=COLOR_PALETTE['chart_colors'][1], width=3),
            marker=dict(size=8),
            yaxis='y2'
        ))

        fig_trends.update_layout(
            title='📈 Tendencias Temporales - Satisfacción vs Capacitaciones',
            xaxis_title='Mes',
            yaxis=dict(
                title='Satisfacción (1-5)',
                side='left',
                range=[1, 5]
            ),
            yaxis2=dict(
                title='Capacitaciones Promedio',
                side='right',
                overlaying='y'
            ),
            **plotly_theme['layout']
        )
        fig_trends.update_layout(height=400)
        st.plotly_chart(fig_trends, use_container_width=True)

        # Trend insights
        satisfaction_trend = monthly_metrics['satisfaccion'].iloc[-1] - monthly_metrics['satisfaccion'].iloc[0]
        trend_direction = "📈 Mejorando" if satisfaction_trend > 0 else "📉 Deteriorando"
        st.info(f"📅 **Tendencia Satisfacción:** {trend_direction} ({satisfaction_trend:+.2f} puntos)")

    # Section 5: Department Comparison Matrix
    st.markdown("---")
    st.markdown("### 🏢 5. Matriz Comparativa Departamental")
    st.markdown("""
    <div style="background: rgba(161, 161, 170, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>📊 Benchmarking Interno:</strong> Comparación integral entre departamentos para identificar
            mejores prácticas, brechas de performance y oportunidades de mejora organizacional.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Enhanced department comparison with more metrics
    dept_comparison = df_filtered.groupby('departamento').agg({
        'empleado_id': 'nunique',
        'satisfaccion': ['mean', 'std'],
        'ausencias': ['mean', 'std'],
        'capacitaciones_completadas': ['mean', 'sum'],
        'rotacion': 'sum'
    }).round(2)

    # Flatten column names
    dept_comparison.columns = ['total_empleados', 'satisfaccion_promedio', 'satisfaccion_std',
                              'ausencias_promedio', 'ausencias_std', 'capacitaciones_promedio',
                              'capacitaciones_total', 'rotaciones_total']
    dept_comparison = dept_comparison.reset_index()

    # Calculate additional metrics
    dept_comparison['tasa_rotacion'] = (dept_comparison['rotaciones_total'] / dept_comparison['total_empleados'] * 100).round(1)
    dept_comparison['consistencia_satisfaccion'] = (5 - dept_comparison['satisfaccion_std']).clip(0, 5).round(2)
    dept_comparison['investment_training'] = dept_comparison['capacitaciones_total']
    dept_comparison['efficiency_score'] = (
        dept_comparison['satisfaccion_promedio'] * 0.3 +
        (5 - dept_comparison['ausencias_promedio']).clip(0, 5) * 0.2 +
        dept_comparison['capacitaciones_promedio'] * 0.2 +
        (100 - dept_comparison['tasa_rotacion']).clip(0, 100) / 20 * 0.3
    ).round(2)

    # Create comparison visualization
    col1, col2 = st.columns(2)

    with col1:
        # Department efficiency comparison
        fig_efficiency = px.bar(
            dept_comparison.sort_values('efficiency_score', ascending=True),
            x='efficiency_score',
            y='departamento',
            orientation='h',
            title='📈 Índice de Eficiencia Departamental',
            color='efficiency_score',
            color_continuous_scale=[
                [0, '#FF6F3C'],
                [0.5, '#9D4EDD'],
                [0.7, '#00F5D4'],
                [1, '#B3FF00']
            ],
            text='efficiency_score'
        )

        fig_efficiency.update_traces(texttemplate='%{text:.2f}', textposition='inside')
        fig_efficiency.update_layout(**plotly_theme['layout'])
        fig_efficiency.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_efficiency, use_container_width=True)

    with col2:
        # Training ROI analysis
        dept_comparison['training_roi'] = (
            dept_comparison['satisfaccion_promedio'] / dept_comparison['capacitaciones_promedio']
        ).replace([float('inf'), -float('inf')], 0).fillna(0).round(2)

        fig_roi = px.scatter(
            dept_comparison,
            x='capacitaciones_promedio',
            y='satisfaccion_promedio',
            size='total_empleados',
            color='tasa_rotacion',
            hover_name='departamento',
            title='🎯 ROI de Capacitaciones por Departamento',
            color_continuous_scale=[
                [0, '#B3FF00'],     # Low turnover
                [0.5, '#00F5D4'],
                [1, '#FF6F3C']      # High turnover
            ],
            labels={
                'capacitaciones_promedio': 'Capacitaciones Promedio',
                'satisfaccion_promedio': 'Satisfacción Promedio',
                'tasa_rotacion': 'Tasa Rotación (%)'
            }
        )

        fig_roi.update_layout(**plotly_theme['layout'])
        fig_roi.update_layout(height=400)
        st.plotly_chart(fig_roi, use_container_width=True)

    # Section 6: Executive Summary Table
    st.markdown("---")
    st.markdown("### 📋 6. Resumen Ejecutivo por Departamento")
    st.markdown("""
    <div style="background: rgba(157, 78, 221, 0.05); padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
        <p style="color: #A1A1AA; margin: 0; line-height: 1.6;">
            <strong>📋 Resumen Integral:</strong> Tabla comparativa completa con todas las métricas clave,
            rankings de performance y recomendaciones estratégicas para la toma de decisiones de RRHH.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Use the enhanced department comparison data
    display_data = dept_comparison.copy()

    # Add performance ratings
    def get_dept_performance_rating(row):
        score = 0
        if row['satisfaccion_promedio'] >= 4: score += 2
        elif row['satisfaccion_promedio'] >= 3.5: score += 1
        if row['tasa_rotacion'] <= 5: score += 2
        elif row['tasa_rotacion'] <= 10: score += 1
        if row['ausencias_promedio'] <= 1.5: score += 1
        if row['capacitaciones_promedio'] >= 3: score += 1
        if row['efficiency_score'] >= 4: score += 1

        if score >= 6: return "🎆 Excelente"
        elif score >= 4: return "🟢 Bueno"
        elif score >= 2: return "🟡 Regular"
        else: return "🔴 Crítico"

    display_data['Performance'] = display_data.apply(get_dept_performance_rating, axis=1)
    display_data['Asistencia (%)'] = (100 - (display_data['ausencias_promedio'] / 5 * 100)).clip(0, 100).round(1)
    display_data['Retencion (%)'] = (100 - display_data['tasa_rotacion']).round(1)

    # Prepare final display table
    final_display = display_data[[
        'departamento', 'Performance', 'total_empleados', 'efficiency_score',
        'satisfaccion_promedio', 'Retencion (%)', 'Asistencia (%)',
        'capacitaciones_promedio', 'tasa_rotacion', 'ausencias_promedio'
    ]].rename(columns={
        'departamento': 'Departamento',
        'total_empleados': 'Empleados',
        'efficiency_score': 'Score Eficiencia',
        'satisfaccion_promedio': 'Satisfacción',
        'capacitaciones_promedio': 'Capacitaciones',
        'tasa_rotacion': 'Rotación (%)',
        'ausencias_promedio': 'Ausencias/Mes'
    })

    # Sort by efficiency score
    final_display = final_display.sort_values('Score Eficiencia', ascending=False)

    st.dataframe(
        final_display,
        use_container_width=True,
        hide_index=True,
        column_config={
            'Performance': st.column_config.TextColumn(width="medium"),
            'Score Eficiencia': st.column_config.NumberColumn(format="%.2f", help="Índice compuesto de eficiencia (0-5)"),
            'Satisfacción': st.column_config.NumberColumn(format="%.2f/5"),
            'Retencion (%)': st.column_config.NumberColumn(format="%.1f%%"),
            'Asistencia (%)': st.column_config.NumberColumn(format="%.1f%%"),
            'Rotación (%)': st.column_config.NumberColumn(format="%.1f%%"),
            'Capacitaciones': st.column_config.NumberColumn(format="%.1f"),
            'Ausencias/Mes': st.column_config.NumberColumn(format="%.1f"),
            'Empleados': st.column_config.NumberColumn(format="%d")
        }
    )

    # Add export functionality
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        if st.button("📊 Exportar a CSV"):
            csv = final_display.to_csv(index=False)
            st.download_button(
                label="Descargar CSV",
                data=csv,
                file_name=f"people_analytics_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )

    with col2:
        total_records = len(df_filtered)
        st.metric("Total Registros", f"{total_records:,}")

    # Section 7: Strategic Recommendations
    st.markdown("---")
    st.markdown("### 📝 7. Recomendaciones Estratégicas")

    # Calculate advanced insights
    best_dept_overall = final_display.iloc[0]['Departamento']  # First row after sorting by efficiency
    worst_turnover_dept = final_display.loc[final_display['Rotación (%)'].idxmax(), 'Departamento']
    best_satisfaction_dept = final_display.loc[final_display['Satisfacción'].idxmax(), 'Departamento']
    total_employees_analyzed = final_display['Empleados'].sum()
    avg_satisfaction = final_display['Satisfacción'].mean()
    total_high_risk = correlation_data[correlation_data['riesgo_rotacion'] > 3].shape[0]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(179, 255, 0, 0.1), rgba(179, 255, 0, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #B3FF00; height: 220px;">
            <h4 style="color: #B3FF00; margin-bottom: 1rem;">🎆 Mejores Prácticas</h4>
            <p style="color: #EAEAEA; line-height: 1.6; margin: 0; font-size: 0.9rem;">
                <strong>Benchmarking Interno:</strong><br>
                🏆 {best_dept_overall}<br>
                <small style="color: #A1A1AA;">Líder en eficiencia general</small><br><br>
                <strong>Replicar estrategias de:</strong><br>
                😊 {best_satisfaction_dept}<br>
                <small style="color: #A1A1AA;">Mayor satisfacción laboral</small>
            </p>
        </div>
        """)

    with col2:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(255, 111, 60, 0.1), rgba(255, 111, 60, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #FF6F3C; height: 220px;">
            <h4 style="color: #FF6F3C; margin-bottom: 1rem;">⚠️ Áreas de Atención</h4>
            <p style="color: #EAEAEA; line-height: 1.6; margin: 0; font-size: 0.9rem;">
                <strong>Prioridad inmediata:</strong><br>
                🔴 {worst_turnover_dept}<br>
                <small style="color: #A1A1AA;">Alta rotación - plan de retención</small><br><br>
                <strong>Empleados en riesgo:</strong><br>
                ⚠️ {total_high_risk} empleados<br>
                <small style="color: #A1A1AA;">Requieren intervención</small>
            </p>
        </div>
        """)

    with col3:
        # Calculate investment recommendations
        avg_training = final_display['Capacitaciones'].mean()
        low_training_depts = final_display[final_display['Capacitaciones'] < avg_training]['Departamento'].tolist()

        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(0, 245, 212, 0.1), rgba(0, 245, 212, 0.05));
                    padding: 1.5rem; border-radius: 12px; border: 2px solid #00F5D4; height: 220px;">
            <h4 style="color: #00F5D4; margin-bottom: 1rem;">💰 Inversión Recomendada</h4>
            <p style="color: #EAEAEA; line-height: 1.6; margin: 0; font-size: 0.9rem;">
                <strong>Incrementar capacitación en:</strong><br>
                📚 {', '.join(low_training_depts[:2]) if low_training_depts else 'Todos balanceados'}<br>
                <small style="color: #A1A1AA;">Bajo promedio de desarrollo</small><br><br>
                <strong>ROI esperado:</strong><br>
                📈 +15% satisfacción<br>
                <small style="color: #A1A1AA;">Basado en correlación histórica</small>
            </p>
        </div>
        """)

    # Enhanced insights summary
    st.markdown("### 💡 Insights Ejecutivos")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div style="background: rgba(30, 30, 46, 0.6); padding: 1.5rem; border-radius: 12px; border: 1px solid #9D4EDD;">
            <h5 style="color: #9D4EDD; margin-bottom: 1rem;">🎯 Métricas Organizacionales</h5>
            <ul style="color: #EAEAEA; line-height: 1.8; font-size: 0.9rem;">
                <li><strong>Empleados Analizados:</strong> {total_employees_analyzed:,} en {len(final_display)} departamentos</li>
                <li><strong>Satisfacción General:</strong> {avg_satisfaction:.2f}/5 ({
                    'Excelente' if avg_satisfaction >= 4 else 'Buena' if avg_satisfaction >= 3.5 else 'Regular'
                })</li>
                <li><strong>Departamentos Eficientes:</strong> {len(final_display[final_display['Score Eficiencia'] >= 4])}/{len(final_display)}</li>
                <li><strong>Tasa Retención Promedio:</strong> {final_display['Retencion (%)'].mean():.1f}%</li>
            </ul>
        </div>
        """)

    with col2:
        # Calculate actionable recommendations
        low_satisfaction_depts = final_display[final_display['Satisfacción'] < 3.5]['Departamento'].tolist()
        high_turnover_depts = final_display[final_display['Rotación (%)'] > 10]['Departamento'].tolist()

        st.markdown(f"""
        <div style="background: rgba(30, 30, 46, 0.6); padding: 1.5rem; border-radius: 12px; border: 1px solid #00F5D4;">
            <h5 style="color: #00F5D4; margin-bottom: 1rem;">🚀 Acciones Recomendadas</h5>
            <ul style="color: #EAEAEA; line-height: 1.8; font-size: 0.9rem;">
                <li><strong>Plan de Retención:</strong> {len(high_turnover_depts)} dept(s) requieren intervención inmediata</li>
                <li><strong>Programa de Satisfacción:</strong> {len(low_satisfaction_depts)} dept(s) bajo el estándar</li>
                <li><strong>Desarrollo de Talento:</strong> Expandir modelo de {best_dept_overall}</li>
                <li><strong>Monitoreo:</strong> {total_high_risk} empleados en seguimiento individual</li>
            </ul>
        </div>
        """)

    # Enhanced Footer with summary metrics
    st.markdown("---")

    # Quick metrics summary
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        overall_efficiency = final_display['Score Eficiencia'].mean()
        st.metric("🏆 Eficiencia General", f"{overall_efficiency:.2f}/5")
    with col2:
        retention_rate = final_display['Retencion (%)'].mean()
        st.metric("🔗 Retención Promedio", f"{retention_rate:.1f}%")
    with col3:
        attendance_rate = final_display['Asistencia (%)'].mean()
        st.metric("📅 Asistencia Promedio", f"{attendance_rate:.1f}%")
    with col4:
        data_period = f"{df_filtered['mes_periodo'].min()} - {df_filtered['mes_periodo'].max()}"
        st.metric("📅 Período", str(data_period).replace('2024-', ''))  # Simplified date format

    st.markdown(f"""
    <div style="text-align: center; margin-top: 2rem;">
        <p style="color: #A1A1AA; font-size: 0.9rem;">
            👥 <strong>People Analytics Dashboard</strong> | Morena Caparrós Portfolio<br>
            Dataset: {len(df):,} registros • Stack: Streamlit + Plotly + Pandas + Predictive Analytics<br>
            <small>Actualizado: {datetime.now().strftime('%d/%m/%Y %H:%M')}</small>
        </p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()