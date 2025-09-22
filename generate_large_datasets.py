#!/usr/bin/env python3
"""
Generador de datasets grandes para visualizaciones
Morena Caparrós - Portfolio
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from faker import Faker

fake = Faker(['es_ES'])
np.random.seed(42)
random.seed(42)

def generate_marketing_data():
    """Genera dataset de marketing con 2000+ registros"""
    print("Generando dataset de Marketing Digital...")

    # Configuración
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 6, 30)

    # Canales y sus características
    channels = {
        'Google Ads': {'base_clics': 1200, 'base_cpa': 8.5, 'volatility': 0.3},
        'Meta': {'base_clics': 950, 'base_cpa': 9.2, 'volatility': 0.4},
        'LinkedIn': {'base_clics': 420, 'base_cpa': 12.1, 'volatility': 0.5},
        'TikTok': {'base_clics': 850, 'base_cpa': 7.8, 'volatility': 0.6},
        'YouTube': {'base_clics': 680, 'base_cpa': 10.5, 'volatility': 0.3},
        'Twitter': {'base_clics': 340, 'base_cpa': 11.8, 'volatility': 0.5}
    }

    # Campañas por canal
    campaigns = {
        'Google Ads': ['Search Brand', 'Search Generic', 'Display Remarketing', 'Shopping'],
        'Meta': ['Feed Video', 'Stories', 'Reels', 'Carousel'],
        'LinkedIn': ['Sponsored Content', 'Text Ads', 'Dynamic Ads'],
        'TikTok': ['In-Feed Video', 'Brand Takeover', 'Hashtag Challenge'],
        'YouTube': ['TrueView', 'Bumper', 'Discovery'],
        'Twitter': ['Promoted Tweets', 'Video Ads', 'Carousel']
    }

    data = []

    # Generar datos día por día
    current_date = start_date
    while current_date <= end_date:
        # Factor estacional (más actividad en Q4)
        seasonal_factor = 1.0
        if current_date.month in [11, 12]:  # Black Friday/Navidad
            seasonal_factor = 1.4
        elif current_date.month in [1, 2]:  # Post-navidad
            seasonal_factor = 0.8
        elif current_date.month in [6, 7]:  # Verano
            seasonal_factor = 0.9

        # Factor día de la semana (menos en fines de semana)
        weekday_factor = 1.0
        if current_date.weekday() >= 5:  # Sábado/Domingo
            weekday_factor = 0.7

        for channel, config in channels.items():
            for campaign in campaigns[channel]:
                # Métricas base con variabilidad
                base_clics = config['base_clics'] * seasonal_factor * weekday_factor
                daily_clics = max(50, int(np.random.normal(
                    base_clics, base_clics * config['volatility']
                )))

                # Impresiones (relación CTR realista)
                ctr = np.random.normal(0.025, 0.01)  # 2.5% CTR promedio
                ctr = max(0.005, min(0.08, ctr))  # Entre 0.5% y 8%
                impresiones = int(daily_clics / ctr)

                # Conversiones (conversion rate realista)
                conversion_rate = np.random.normal(0.08, 0.03)  # 8% CR promedio
                conversion_rate = max(0.02, min(0.20, conversion_rate))
                conversiones = max(1, int(daily_clics * conversion_rate))

                # Costo (basado en CPA objetivo + variabilidad)
                target_cpa = config['base_cpa']
                actual_cpa = np.random.normal(target_cpa, target_cpa * 0.2)
                actual_cpa = max(5.0, actual_cpa)
                costo = round(conversiones * actual_cpa, 2)

                # ROI simulado (asumiendo valor promedio de conversión $45)
                revenue = conversiones * 45
                roi = ((revenue - costo) / costo * 100) if costo > 0 else 0

                data.append({
                    'fecha': current_date.strftime('%Y-%m-%d'),
                    'canal': channel,
                    'campana': campaign,
                    'clics': daily_clics,
                    'impresiones': impresiones,
                    'conversiones': conversiones,
                    'costo': costo,
                    'revenue': round(revenue, 2),
                    'ctr': round(ctr * 100, 2),
                    'conversion_rate': round(conversion_rate * 100, 2),
                    'cpa': round(actual_cpa, 2),
                    'roi': round(roi, 1)
                })

        current_date += timedelta(days=1)

    df = pd.DataFrame(data)
    print(f"Dataset generado: {len(df)} registros")
    return df

def generate_rrhh_data():
    """Genera dataset de RRHH con 2000+ registros"""
    print("Generando dataset de People Analytics...")

    # Configuración
    departments = {
        'IT': {'size': 45, 'satisfaction_base': 4.2, 'turnover_rate': 0.08},
        'Marketing': {'size': 32, 'satisfaction_base': 4.4, 'turnover_rate': 0.06},
        'Ventas': {'size': 58, 'satisfaction_base': 3.9, 'turnover_rate': 0.12},
        'RRHH': {'size': 12, 'satisfaction_base': 4.5, 'turnover_rate': 0.04},
        'Finanzas': {'size': 28, 'satisfaction_base': 4.1, 'turnover_rate': 0.07},
        'Operaciones': {'size': 35, 'satisfaction_base': 4.0, 'turnover_rate': 0.09}
    }

    positions = {
        'IT': ['Desarrollador Jr', 'Desarrollador Sr', 'DevOps', 'QA', 'Arquitecto', 'PM Técnico'],
        'Marketing': ['Content Creator', 'Social Media', 'SEO Specialist', 'Marketing Manager', 'Designer'],
        'Ventas': ['Sales Rep', 'Account Manager', 'Sales Manager', 'Business Development'],
        'RRHH': ['Recruiter', 'HR Business Partner', 'Compensation Analyst', 'HR Manager'],
        'Finanzas': ['Analista', 'Controller', 'Finance Manager', 'Auditor'],
        'Operaciones': ['Supervisor', 'Coordinador', 'Operations Manager', 'Analyst']
    }

    # Generar empleados únicos
    employees = []
    employee_id = 1

    for dept, config in departments.items():
        for _ in range(config['size']):
            hire_date = fake.date_between(start_date='-3y', end_date='-1m')
            employees.append({
                'empleado_id': f'E{employee_id:04d}',
                'nombre': fake.name(),
                'departamento': dept,
                'posicion': random.choice(positions[dept]),
                'fecha_contratacion': hire_date,
                'salario': np.random.normal(
                    50000 if dept != 'IT' else 65000, 15000
                ),
                'satisfaction_tendency': config['satisfaction_base']
            })
            employee_id += 1

    # Generar datos mensuales para cada empleado
    data = []
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 6, 30)

    current_date = start_date
    while current_date <= end_date:
        for emp in employees:
            # Verificar si el empleado ya estaba contratado
            if current_date.date() < emp['fecha_contratacion']:
                continue

            # Simular rotación (algunos empleados pueden irse)
            if random.random() < departments[emp['departamento']]['turnover_rate'] / 12:
                rotacion = 1
                # Eliminar empleado de futuras fechas
                emp['fecha_salida'] = current_date.date()
            else:
                rotacion = 0

            # Solo continuar si el empleado no ha salido
            if 'fecha_salida' in emp and current_date.date() > emp['fecha_salida']:
                continue

            # Ausencias (más en invierno por gripes)
            seasonal_absence = 1.2 if current_date.month in [12, 1, 2] else 1.0
            ausencias = np.random.poisson(1.5 * seasonal_absence)
            ausencias = min(ausencias, 8)  # Máximo 8 ausencias por mes

            # Capacitaciones (más al inicio del año)
            training_boost = 1.5 if current_date.month in [1, 2, 3] else 1.0
            capacitaciones = np.random.poisson(1.2 * training_boost)
            capacitaciones = min(capacitaciones, 6)

            # Satisfacción (con tendencia personal y eventos aleatorios)
            base_satisfaction = emp['satisfaction_tendency']
            # Factores que afectan satisfacción
            if capacitaciones > 2:
                base_satisfaction += 0.2  # Las capacitaciones mejoran satisfacción
            if ausencias > 4:
                base_satisfaction -= 0.3  # Muchas ausencias pueden indicar estrés

            # Variabilidad aleatoria
            satisfaction = np.random.normal(base_satisfaction, 0.4)
            satisfaction = max(1, min(5, round(satisfaction)))

            # Horas extras (más en ciertos departamentos)
            overtime_base = 8 if emp['departamento'] in ['IT', 'Finanzas'] else 4
            horas_extra = max(0, np.random.poisson(overtime_base))

            data.append({
                'empleado_id': emp['empleado_id'],
                'nombre': emp['nombre'],
                'departamento': emp['departamento'],
                'posicion': emp['posicion'],
                'mes': current_date.strftime('%Y-%m'),
                'ausencias': ausencias,
                'rotacion': rotacion,
                'capacitaciones_completadas': capacitaciones,
                'satisfaccion': satisfaction,
                'horas_extra': horas_extra,
                'salario': round(emp['salario']),
                'antiguedad_meses': (current_date.date() - emp['fecha_contratacion']).days // 30
            })

        # Siguiente mes
        if current_date.month == 12:
            current_date = current_date.replace(year=current_date.year + 1, month=1)
        else:
            current_date = current_date.replace(month=current_date.month + 1)

    df = pd.DataFrame(data)
    print(f"Dataset generado: {len(df)} registros")
    return df

def generate_support_data():
    """Genera dataset de customer support con 2000+ registros"""
    print("Generando dataset de Customer Support...")

    # Configuración
    ticket_types = {
        'Técnico': {'weight': 35, 'avg_resolution': 6.2, 'satisfaction': 3.8},
        'Facturación': {'weight': 25, 'avg_resolution': 4.1, 'satisfaction': 4.2},
        'Acceso': {'weight': 20, 'avg_resolution': 2.8, 'satisfaction': 4.6},
        'General': {'weight': 20, 'avg_resolution': 5.5, 'satisfaction': 4.0}
    }

    channels = {
        'Email': {'weight': 40, 'resolution_factor': 1.2, 'satisfaction_factor': 1.0},
        'Chat': {'weight': 35, 'resolution_factor': 0.8, 'satisfaction_factor': 1.1},
        'Teléfono': {'weight': 25, 'resolution_factor': 0.9, 'satisfaction_factor': 1.2}
    }

    agents = [f'Agent_{i:03d}' for i in range(1, 25)]  # 24 agentes

    data = []
    ticket_id = 1

    # Generar tickets día por día
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 6, 30)

    current_date = start_date
    while current_date <= end_date:
        # Volumen diario (más en días laborales)
        base_volume = 15
        if current_date.weekday() < 5:  # Lunes a viernes
            daily_volume = np.random.poisson(base_volume * 1.2)
        else:  # Fines de semana
            daily_volume = np.random.poisson(base_volume * 0.6)

        # Factor estacional (más tickets post-vacaciones y fin de año)
        seasonal_factor = 1.0
        if current_date.month in [1, 9]:  # Post-vacaciones
            seasonal_factor = 1.3
        elif current_date.month in [12]:  # Fin de año
            seasonal_factor = 1.4
        elif current_date.month in [7, 8]:  # Vacaciones
            seasonal_factor = 0.8

        daily_volume = int(daily_volume * seasonal_factor)

        for _ in range(daily_volume):
            # Seleccionar tipo de ticket
            tipo = np.random.choice(
                list(ticket_types.keys()),
                p=[t['weight']/100 for t in ticket_types.values()]
            )

            # Seleccionar canal
            canal = np.random.choice(
                list(channels.keys()),
                p=[c['weight']/100 for c in channels.values()]
            )

            # Calcular tiempo de resolución
            base_time = ticket_types[tipo]['avg_resolution']
            channel_factor = channels[canal]['resolution_factor']

            # Agregar variabilidad por agente (algunos son más rápidos)
            agent = random.choice(agents)
            agent_factor = np.random.normal(1.0, 0.2)  # Variabilidad del agente

            resolution_time = base_time * channel_factor * agent_factor
            resolution_time = max(0.5, np.random.normal(resolution_time, resolution_time * 0.3))

            # Hora de creación (más tickets en horario laboral)
            if current_date.weekday() < 5:  # Día laboral
                hour = np.random.choice(range(8, 19), p=[0.05, 0.08, 0.12, 0.15, 0.15, 0.12, 0.08, 0.1, 0.08, 0.05, 0.02])
            else:  # Fin de semana
                hour = np.random.choice(range(10, 16), p=[0.15, 0.2, 0.25, 0.2, 0.15, 0.05])

            created_at = current_date.replace(
                hour=hour,
                minute=random.randint(0, 59),
                second=random.randint(0, 59)
            )

            # Calcular satisfacción
            base_satisfaction = ticket_types[tipo]['satisfaction']
            channel_satisfaction = channels[canal]['satisfaction_factor']

            # La satisfacción se ve afectada por el tiempo de resolución
            if resolution_time <= 4:
                time_satisfaction_boost = 0.5
            elif resolution_time <= 8:
                time_satisfaction_boost = 0
            else:
                time_satisfaction_boost = -0.5

            final_satisfaction = base_satisfaction * channel_satisfaction + time_satisfaction_boost
            final_satisfaction = max(1, min(5, np.random.normal(final_satisfaction, 0.4)))
            final_satisfaction = round(final_satisfaction)

            # Prioridad basada en tipo
            priority_map = {
                'Técnico': random.choices(['Alta', 'Media', 'Baja'], weights=[0.4, 0.4, 0.2])[0],
                'Acceso': random.choices(['Alta', 'Media', 'Baja'], weights=[0.6, 0.3, 0.1])[0],
                'Facturación': random.choices(['Alta', 'Media', 'Baja'], weights=[0.3, 0.5, 0.2])[0],
                'General': random.choices(['Alta', 'Media', 'Baja'], weights=[0.1, 0.3, 0.6])[0]
            }

            data.append({
                'ticket_id': f'T{ticket_id:06d}',
                'fecha': current_date.strftime('%Y-%m-%d'),
                'hora_creacion': created_at.strftime('%H:%M:%S'),
                'tipo': tipo,
                'canal': canal,
                'agente': agent,
                'prioridad': priority_map[tipo],
                'tiempo_resolucion_horas': round(resolution_time, 1),
                'satisfaccion': final_satisfaction,
                'sla_cumplido': 1 if resolution_time <= 8 else 0,
                'escalado': 1 if resolution_time > 12 else 0,
                'reabiertas': 1 if random.random() < 0.08 else 0  # 8% de tickets reabiertos
            })

            ticket_id += 1

        current_date += timedelta(days=1)

    df = pd.DataFrame(data)
    print(f"Dataset generado: {len(df)} registros")
    return df

def main():
    """Genera todos los datasets grandes"""
    print("Generando datasets grandes para visualizaciones...")
    print("=" * 60)

    # Generar datasets
    marketing_df = generate_marketing_data()
    rrhh_df = generate_rrhh_data()
    support_df = generate_support_data()

    # Guardar archivos
    print("\nGuardando archivos...")
    marketing_df.to_csv('visualizaciones/datasets/marketing.csv', index=False)
    print(f"Marketing: {len(marketing_df)} registros -> visualizaciones/datasets/marketing.csv")

    rrhh_df.to_csv('visualizaciones/datasets/rrhh.csv', index=False)
    print(f"RRHH: {len(rrhh_df)} registros -> visualizaciones/datasets/rrhh.csv")

    support_df.to_csv('visualizaciones/datasets/customer_support.csv', index=False)
    print(f"Support: {len(support_df)} registros -> visualizaciones/datasets/customer_support.csv")

    print("\nTodos los datasets han sido generados exitosamente!")
    print(f"Total de registros: {len(marketing_df) + len(rrhh_df) + len(support_df):,}")

if __name__ == "__main__":
    main()