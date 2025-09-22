# 🎫 Chat con tus Datos - Tickets de Soporte

Una aplicación en Streamlit que permite consultar un dataset de tickets de atención al cliente usando lenguaje natural. El sistema interpreta las consultas, las transforma en queries de pandas y muestra los resultados en tablas y gráficos dinámicos.

## 🚀 Características

- **Consultas en lenguaje natural**: Pregunta directamente en español sobre los datos
- **Doble opción de IA**: OpenAI GPT-3.5 o Groq con Llama-3 (GRATIS)
- **Análisis automático**: Convierte preguntas a código Python usando IA
- **Visualizaciones dinámicas**: Genera gráficos automáticamente con Plotly
- **Dataset realista**: 1500+ tickets ficticios pero realistas
- **Interfaz intuitiva**: Desarrollado con Streamlit para facilidad de uso

## 🤖 Proveedores de IA Soportados

### OpenAI GPT-3.5
- ✅ Modelo avanzado y preciso
- ❌ Requiere API Key de pago
- 🔗 [Obtener API Key](https://platform.openai.com/api-keys)

### Groq con Llama-3 (RECOMENDADO)
- ✅ **COMPLETAMENTE GRATIS**
- ✅ Súper rápido (hasta 10x más rápido que OpenAI)
- ✅ Modelo open-source Llama-3 8B
- ✅ Sin límites estrictos de uso
- 🔗 [Obtener API Key GRATIS](https://console.groq.com/keys)

## 📊 Dataset

El archivo `tickets_soporte.csv` contiene las siguientes columnas:

- **ticket_id**: Identificador único del ticket
- **fecha**: Fecha de creación (YYYY-MM-DD)
- **tipo**: Tipo de reclamo (Facturación, Técnico, Acceso, General, Producto, Cancelación)
- **tiempo_resolucion_horas**: Tiempo total hasta resolución en horas
- **satisfaccion**: Rating de satisfacción del 1 al 5
- **canal**: Canal de contacto (Chat, Email, Teléfono, WhatsApp)

### Estadísticas del Dataset
- **1500 tickets** generados desde marzo 2024 hasta septiembre 2025
- **Tiempo promedio de resolución**: ~24 horas
- **Satisfacción promedio**: 3.4/5
- **Distribución realista** por tipos y canales

## 🛠️ Instalación

### Prerrequisitos
- Python 3.8 o superior
- API Key de OpenAI (pago) O Groq (gratis)

### Pasos de instalación

1. **Clona o descarga el proyecto**
```bash
git clone <repository-url>
cd Portfolio
```

2. **Instala las dependencias**
```bash
pip install -r requirements.txt
```

3. **Genera el dataset (opcional)**
```bash
python generate_dataset.py
```
*El dataset ya está incluido en el repositorio*

4. **Configura las API keys (opcional)**
```bash
cp .env.example .env
# Edita .env y agrega tus API keys
```

5. **Ejecuta la aplicación**
```bash
streamlit run app.py
```

6. **Abre tu navegador**
La aplicación se abrirá automáticamente en `http://localhost:8501`

## 🔑 Configuración de API Key

### Método 1: Archivo .env (Recomendado)
```bash
# Copia el archivo de ejemplo
cp .env.example .env

# Edita .env y agrega tu API key:
GROQ_API_KEY=tu_api_key_aqui
```

### Método 2: Interfaz de Streamlit

#### Opción A: Groq (RECOMENDADO - GRATIS)
1. Ve a [Groq Console](https://console.groq.com/keys)
2. Crea una cuenta gratuita
3. Genera tu API Key (sin costo)
4. En la aplicación, selecciona "Groq (Llama-3) - GRATIS"
5. Ingresa tu API Key en la barra lateral

#### Opción B: OpenAI (Pago)
1. Ve a [OpenAI](https://platform.openai.com/api-keys)
2. Obtén tu API Key (requiere métodos de pago)
3. En la aplicación, selecciona "OpenAI (GPT-3.5)"
4. Ingresa tu API Key en la barra lateral

¡Listo para hacer consultas!

## 🎉 ¿Por qué Groq es la Mejor Opción?

Esta aplicación se diferencia porque **explora alternativas innovadoras** más allá de OpenAI:

### 🚀 Groq + Llama-3: El Futuro del AI
- **100% GRATUITO**: Sin límites de uso ni pagos
- **Velocidad extrema**: Hasta 10x más rápido que OpenAI
- **Open Source**: Transparencia total del modelo
- **Sin restricciones**: Ideal para experimentar y aprender
- **Misma calidad**: Llama-3 8B rivaliza con GPT-3.5

### 💡 Mensaje de Diferenciación
> "Mi app soporta OpenAI **y también** una opción gratuita cloud con Groq para correr modelos open-source. Esto demuestra que exploro alternativas innovadoras más allá de las opciones tradicionales."

## 💬 Ejemplos de Consultas

La aplicación soporta consultas en lenguaje natural como:

### Consultas Básicas
- "¿Cuál es el tiempo promedio de resolución?"
- "¿Cuántos tickets hay por tipo?"
- "¿Qué canal tuvo mayor satisfacción promedio?"

### Consultas Específicas
- "¿Cuál es el tiempo promedio de resolución en reclamos de facturación?"
- "Mostrame los tipos de ticket más frecuentes en 2024"
- "¿Cuántos tickets se resolvieron en menos de 24 horas?"

### Consultas con Visualizaciones
- "Dame un gráfico de tickets por mes"
- "Compará el tiempo de resolución entre soporte técnico y facturación"
- "Satisfacción promedio por canal en gráfico de barras"

### Consultas Avanzadas
- "¿Qué mes tuvo más tickets técnicos?"
- "Promedio de satisfacción por tipo de ticket y canal"
- "Evolución mensual de la satisfacción del cliente"

## 📁 Estructura del Proyecto

```
Portfolio/
│
├── app.py                    # Aplicación principal de Streamlit
├── generate_dataset.py       # Script para generar el dataset
├── tickets_soporte.csv       # Dataset de tickets (generado)
├── requirements.txt          # Dependencias de Python
└── README.md                # Documentación
```

## 🔧 Funcionalidades Técnicas

### Backend
- **Doble opción de IA**: OpenAI GPT-3.5 o Groq Llama-3 para interpretar consultas
- **Pandas** para manipulación y análisis de datos
- **Código Python dinámico** generado automáticamente

### Frontend
- **Streamlit** para la interfaz web
- **Plotly** para visualizaciones interactivas
- **Diseño responsive** y fácil de usar

### Procesamiento de Consultas
1. El usuario selecciona el proveedor de IA (OpenAI o Groq)
2. El usuario ingresa una pregunta en español
3. La IA interpreta la consulta y genera código Python
4. El código se ejecuta sobre el dataset con pandas
5. Los resultados se muestran en tablas y/o gráficos

## 🎯 Casos de Uso

- **Análisis de KPIs**: Tiempo de resolución, satisfacción del cliente
- **Identificación de patrones**: Canales más efectivos, tipos de problemas frecuentes
- **Reporting automático**: Generar reportes con consultas en lenguaje natural
- **Exploración de datos**: Investigar tendencias sin conocimiento técnico

## 🚦 Solución de Problemas

### Error: "No se encontró el archivo tickets_soporte.csv"
```bash
python generate_dataset.py
```

### Error: "No module named 'streamlit'"
```bash
pip install -r requirements.txt
```

### Error: API Key inválida
- **Para OpenAI**: Verifica que tu API Key sea correcta y tengas créditos
- **Para Groq**: Verifica que tu API Key sea correcta (es gratis, no requiere créditos)

### La aplicación no responde consultas
- Revisa tu conexión a internet
- Verifica que la API Key esté configurada correctamente

## 📈 Posibles Extensiones

- **Filtros manuales** por fecha y tipo de ticket
- **Carga de CSV personalizado** para análisis de otros datasets
- **Exportación de resultados** como Excel o PDF
- **Más tipos de visualizaciones** (mapas de calor, etc.)
- **Historial de consultas** para reutilizar análisis

## 🤝 Contribución

¡Las contribuciones son bienvenidas! Algunas ideas:

- Mejorar la precisión del procesamiento de lenguaje natural
- Añadir más tipos de gráficos
- Optimizar el rendimiento
- Añadir tests automatizados

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

---

**Desarrollado con ❤️ usando Streamlit y OpenAI**