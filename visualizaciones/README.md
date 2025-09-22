# 📊 Sección Visualizaciones - Morena Caparrós Portfolio

## 🎯 Descripción General

Esta sección contiene **3 dashboards especializados** que demuestran competencias en Business Intelligence, análisis de datos y visualización interactiva. Cada dashboard está desarrollado con **Streamlit + Plotly** y presenta casos de uso reales con datos ficticios.

## 🏗️ Estructura del Proyecto

```
visualizaciones/
├── datasets/                    # Datos ficticios para cada dominio
│   ├── marketing.csv           # Campañas publicitarias (6 meses)
│   ├── rrhh.csv               # Datos de empleados y RRHH
│   └── customer_support.csv   # Tickets de soporte al cliente
├── apps/                       # Aplicaciones Streamlit independientes
│   ├── marketing_app.py        # Dashboard de Marketing Digital
│   ├── rrhh_app.py            # Dashboard de People Analytics
│   └── customer_support_app.py # Dashboard de Customer Support
├── assets/                     # Screenshots y recursos
└── README.md                   # Esta documentación
```

## 📊 Dashboards Incluidos

### 1. 🎯 Marketing Digital Dashboard

**Archivo**: `apps/marketing_app.py`
**Dataset**: `datasets/marketing.csv`

#### Funcionalidades
- **KPIs Principales**: Clics, Impresiones, Conversiones, ROI
- **Análisis por Canal**: Google Ads, Meta, LinkedIn
- **Métricas de Performance**: CTR, CPA, Conversion Rate
- **Evolución Temporal**: Tendencias de conversiones por mes
- **Filtros Interactivos**: Por canal y rango de fechas

#### Datos del Dataset
- **Período**: Enero a Junio 2024 (6 meses)
- **Registros**: 95 entradas diarias por canal
- **Canales**: Google Ads, Meta, LinkedIn
- **Métricas**: Clics, Impresiones, Conversiones, Costo

#### Columnas del Dataset
```csv
fecha,canal,clics,impresiones,conversiones,costo
2024-01-01,Google Ads,1250,45000,95,850.00
```

#### Insights Automatizados
- Canal con mejor ROI
- Tendencias de performance mensual
- Análisis de eficiencia por canal
- Recomendaciones de optimización

---

### 2. 👥 People Analytics Dashboard

**Archivo**: `apps/rrhh_app.py`
**Dataset**: `datasets/rrhh.csv`

#### Funcionalidades
- **KPIs de RRHH**: Empleados activos, Satisfacción, Ausencias, Capacitaciones
- **Análisis de Rotación**: Por departamento y período
- **Tracking de Ausencias**: Evolución mensual
- **Satisfacción Laboral**: Distribución y correlaciones
- **Desarrollo del Talento**: Capacitaciones completadas

#### Datos del Dataset
- **Período**: Enero a Junio 2024
- **Empleados**: 24 empleados únicos
- **Departamentos**: IT, Marketing, Ventas, RRHH
- **Métricas**: Ausencias, Rotación, Capacitaciones, Satisfacción

#### Columnas del Dataset
```csv
empleado_id,departamento,mes,ausencias,rotacion,capacitaciones_completadas,satisfaccion
E001,IT,2024-01,2,0,3,4
```

#### Análisis Incluidos
- Correlación capacitación vs satisfacción
- Tendencias de rotación por área
- Performance departamental
- Insights de retención

---

### 3. 🎧 Customer Support Dashboard

**Archivo**: `apps/customer_support_app.py`
**Dataset**: `datasets/customer_support.csv`

#### Funcionalidades
- **Gestión de Tickets**: Volumen, tipos y resolución
- **SLA Tracking**: Cumplimiento de objetivos (≤8h)
- **Análisis Multi-Canal**: Email, Chat, Teléfono
- **Satisfacción del Cliente**: Ratings y distribución
- **Performance Temporal**: Tendencias y patrones

#### Datos del Dataset
- **Período**: Enero a Junio 2024
- **Tickets**: 130 tickets procesados
- **Tipos**: Técnico, Facturación, Acceso, General
- **Canales**: Email, Chat, Teléfono

#### Columnas del Dataset
```csv
ticket_id,fecha,tipo,canal,tiempo_resolucion_horas,satisfaccion
T001,2024-01-01,Facturación,Email,4.5,4
```

#### Métricas Clave
- SLA Cumplimiento (objetivo: 90%)
- Tiempo promedio de resolución
- Satisfacción por canal
- Distribución de carga de trabajo

## 🚀 Instrucciones de Ejecución

### Prerrequisitos
```bash
pip install streamlit plotly pandas numpy
```

### Ejecutar Dashboards Individuales
```bash
# Dashboard de Marketing Digital
streamlit run visualizaciones/apps/marketing_app.py

# Dashboard de People Analytics
streamlit run visualizaciones/apps/rrhh_app.py

# Dashboard de Customer Support
streamlit run visualizaciones/apps/customer_support_app.py
```

### Ejecutar Portfolio Completo
```bash
# Desde el directorio raíz del proyecto
streamlit run portfolio_main.py
```

## 🎨 Características de Diseño

### Paleta de Colores
- **Primary**: #B3FF00 (Verde Lima)
- **Secondary**: #00F5D4 (Turquesa)
- **Accent**: #9D4EDD (Morado)
- **Warning**: #FF6F3C (Naranja)
- **Background**: Dark theme optimizado

### Componentes UI
- **KPI Cards**: Métricas destacadas con colores dinámicos
- **Charts Interactivos**: Plotly con tema personalizado
- **Filtros Dinámicos**: Selectbox y date inputs
- **Responsive Design**: Adaptable a móvil y desktop

### UX Features
- **Loading States**: Spinners para feedback
- **Error Handling**: Mensajes informativos
- **Tooltips**: Ayuda contextual
- **Color Coding**: Estados visual por performance

## 🔧 Stack Tecnológico

### Frontend
- **Streamlit**: Framework de aplicación web
- **Plotly**: Librería de visualización interactiva
- **CSS Custom**: Estilos personalizados

### Backend
- **Pandas**: Manipulación y análisis de datos
- **NumPy**: Operaciones numéricas
- **Python 3.8+**: Lenguaje base

### Datos
- **CSV Files**: Almacenamiento de datasets
- **DateTime**: Manejo de series temporales
- **Caching**: Optimización de performance con `@st.cache_data`

## 📈 Casos de Uso Empresariales

### Marketing Digital
- **Optimización de Campañas**: ROI por canal
- **Budget Allocation**: Asignación de presupuesto
- **Performance Tracking**: KPIs en tiempo real
- **Competitive Analysis**: Benchmarking

### People Analytics
- **Retención de Talento**: Predicción de rotación
- **Engagement**: Satisfacción laboral
- **Desarrollo**: Tracking de capacitaciones
- **Productividad**: Análisis de ausencias

### Customer Support
- **SLA Management**: Cumplimiento de objetivos
- **Customer Satisfaction**: NPS y ratings
- **Resource Planning**: Distribución de carga
- **Process Optimization**: Mejora continua

## 🎯 Próximas Mejoras

### Funcionalidades Planeadas
- [ ] **Conexión a Bases de Datos**: PostgreSQL, MySQL
- [ ] **APIs en Tiempo Real**: Integración con sistemas live
- [ ] **Machine Learning**: Modelos predictivos
- [ ] **Exportación Avanzada**: PDF, Excel, Power BI
- [ ] **Alertas Automáticas**: Notificaciones por email

### Optimizaciones Técnicas
- [ ] **Containerización**: Docker deployment
- [ ] **CI/CD Pipeline**: Automatización de deployment
- [ ] **Testing**: Unit tests y integration tests
- [ ] **Performance**: Lazy loading y optimizaciones
- [ ] **Security**: Autenticación y autorización

## 📞 Contacto

**Morena Caparrós**
📧 Email: [pendiente]
💼 LinkedIn: [pendiente]
🌐 Portfolio: [en desarrollo]

---

## 📝 Notas de Desarrollo

### Datos Ficticios
Todos los datasets son **completamente ficticios** y generados específicamente para demostración. Los patrones y tendencias están diseñados para ser realistas y representativos de casos de uso reales.

### Escalabilidad
Las aplicaciones están diseñadas para ser **fácilmente escalables**:
- Modular design pattern
- Configuración centralizada de estilos
- Funciones reutilizables
- Clean code practices

### Performance
- **Caching estratégico** con `@st.cache_data`
- **Lazy loading** de componentes pesados
- **Optimización de queries** en pandas
- **Responsive design** para múltiples dispositivos

---

*Desarrollado por Morena Caparrós como parte de su portfolio profesional de Data Analytics y Business Intelligence.*