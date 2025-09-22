"""
Configuración de colores y estilos para la aplicación
"""

# Paleta de colores principal - ELEGANTE Y SOFISTICADA
COLOR_PALETTE = {
    # Colores primarios - Minimal vibrante
    "primary": "#6C63FF",      # Azul lavanda (títulos, botones)
    "secondary": "#FF6B6B",    # Coral moderno (acentos)
    "accent": "#3ED598",       # Verde menta suave (highlights)

    # Colores de fondo - Clean minimal
    "background": "#FFFFFF",   # Blanco limpio
    "surface": "#F8F9FA",      # Gris muy claro para diferenciación
    "card": "#FFFFFF",         # Blanco para tarjetas

    # Colores de estado - Minimal vibrante
    "success": "#3ED598",      # Verde menta suave
    "warning": "#F9C74F",      # Amarillo mostaza
    "error": "#FF6B6B",        # Coral moderno
    "info": "#6C63FF",         # Azul lavanda

    # Colores de texto - Clean minimal
    "text_primary": "#111111",   # Negro profundo (legible)
    "text_secondary": "#555555", # Gris medio elegante
    "text_muted": "#999999",     # Gris suave para elementos menos importantes

    # Colores para gráficos - Minimal vibrante
    "chart_colors": [
        "#6C63FF",  # Azul lavanda
        "#FF6B6B",  # Coral moderno
        "#3ED598",  # Verde menta suave
        "#F9C74F",  # Amarillo mostaza
        "#A78BFA",  # Violeta suave
        "#FB7185",  # Rosa coral
        "#34D399",  # Verde esmeralda
        "#FBBF24",  # Amarillo dorado
        "#818CF8",  # Índigo suave
        "#F87171",  # Rojo suave
        "#10B981",  # Verde teal
        "#F59E0B",  # Ámbar
        "#8B5CF6",  # Violeta
        "#EF4444",  # Rojo vibrante
        "#06B6D4",  # Cyan moderno
    ]
}

def get_custom_css():
    """Genera CSS personalizado para Streamlit - MINIMAL VIBRANTE"""
    return f"""
    <style>
    /* Importar fuentes modernas */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800;900&family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@300;400;500;600;700&display=swap');

    /* Variables CSS MINIMAL VIBRANTE */
    :root {{
        --primary-color: {COLOR_PALETTE['primary']};
        --secondary-color: {COLOR_PALETTE['secondary']};
        --accent-color: {COLOR_PALETTE['accent']};
        --success-color: {COLOR_PALETTE['success']};
        --warning-color: {COLOR_PALETTE['warning']};
        --error-color: {COLOR_PALETTE['error']};
        --background: {COLOR_PALETTE['background']};
        --surface: {COLOR_PALETTE['surface']};
        --card: {COLOR_PALETTE['card']};
        --text-primary: {COLOR_PALETTE['text_primary']};
        --text-secondary: {COLOR_PALETTE['text_secondary']};
        --text-muted: {COLOR_PALETTE['text_muted']};
    }}

    /* Animaciones suaves */
    @keyframes fadeInUp {{
        from {{
            opacity: 0;
            transform: translateY(30px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}

    @keyframes typing {{
        from {{ width: 0; }}
        to {{ width: 100%; }}
    }}

    @keyframes blink {{
        0%, 50% {{ border-color: transparent; }}
        51%, 100% {{ border-color: var(--primary-color); }}
    }}

    /* Fondo principal MINIMAL LIMPIO */
    .main {{
        background: var(--background) !important;
        color: var(--text-primary) !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        min-height: 100vh;
        position: relative;
        animation: fadeInUp 0.8s ease-out;
    }}

    /* Eliminamos el overlay para mantener limpieza minimal */

    /* Transiciones globales suaves */
    * {{
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }}

    /* Forzar estilo minimal en toda la app */
    .stApp {{
        background: var(--background) !important;
    }}

    .block-container {{
        background: var(--background) !important;
        padding: 3rem 2rem;
        margin: 0;
        max-width: 1200px;
        border-radius: 0;
        box-shadow: none;
        border: none;
    }}

    /* Header principal MINIMAL */
    .main h1 {{
        color: var(--text-primary) !important;
        font-family: 'Poppins', -apple-system, BlinkMacSystemFont, sans-serif;
        font-weight: 800;
        font-size: 3.5rem;
        text-align: center;
        margin-bottom: 1rem;
        line-height: 1.1;
        letter-spacing: -0.02em;
        position: relative;
        animation: fadeInUp 1s ease-out;
    }}

    /* Efecto de typing para el hero */
    .typing-text {{
        overflow: hidden;
        border-right: 3px solid var(--primary-color);
        white-space: nowrap;
        margin: 0 auto;
        animation: typing 3.5s steps(40, end), blink 0.75s step-end infinite;
    }}

    /* Subheaders MINIMAL */
    .main h2 {{
        color: var(--primary-color) !important;
        font-family: 'Poppins', -apple-system, BlinkMacSystemFont, sans-serif;
        font-weight: 700;
        font-size: 2rem;
        margin-top: 3rem;
        margin-bottom: 1.5rem;
        line-height: 1.2;
        letter-spacing: -0.01em;
        position: relative;
        animation: fadeInUp 0.8s ease-out;
    }}

    .main h2::after {{
        content: '';
        position: absolute;
        bottom: -8px;
        left: 0;
        width: 60px;
        height: 3px;
        background: linear-gradient(90deg, var(--primary-color), var(--accent-color));
        border-radius: 2px;
    }}

    .main h3 {{
        color: var(--text-primary) !important;
        font-family: 'Poppins', -apple-system, BlinkMacSystemFont, sans-serif;
        font-weight: 600;
        font-size: 1.5rem;
        margin-top: 2rem;
        margin-bottom: 1rem;
        line-height: 1.3;
    }}

    .main h4 {{
        color: var(--secondary-color) !important;
        font-family: 'Space Grotesk', monospace;
        font-weight: 600;
        font-size: 1.25rem;
        margin-bottom: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}

    .main h5 {{
        color: var(--text-primary) !important;
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        font-size: 1.1rem;
        margin-bottom: 0.5rem;
    }}

    /* Métricas DARK MODE CON ACENTOS NEÓN */
    div[data-testid="metric-container"] {{
        background: linear-gradient(135deg,
            rgba(30, 30, 46, 0.9),
            rgba(42, 42, 58, 0.9)) !important;
        border: 2px solid #00F5D4;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow:
            0 8px 25px rgba(0,0,0, 0.5),
            0 0 20px rgba(0, 245, 212, 0.2),
            inset 0 1px 0 rgba(179, 255, 0, 0.1);
        backdrop-filter: blur(15px);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }}

    div[data-testid="metric-container"]:hover {{
        transform: translateY(-2px);
        box-shadow:
            0 8px 20px rgba(74, 102, 155, 0.2),
            0 4px 8px rgba(0, 0, 0, 0.15);
    }}

    div[data-testid="metric-container"] > div {{
        color: #EAEAEA !important;
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        font-size: 1.8rem;
        position: relative;
        z-index: 2;
        text-shadow: 0 0 5px rgba(179, 255, 0, 0.3);
    }}

    div[data-testid="metric-container"] label {{
        color: #A1A1AA !important;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-size: 1rem;
    }}

    /* Botones NEÓN DARK MODE */
    .stButton > button {{
        background: linear-gradient(135deg, #00F5D4, #B3FF00);
        color: #121212;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 1.5rem;
        font-weight: 700;
        font-family: 'Inter', sans-serif;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        box-shadow:
            0 4px 15px rgba(0, 245, 212, 0.3),
            0 0 20px rgba(179, 255, 0, 0.2);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }}

    .stButton > button:hover {{
        background: linear-gradient(135deg, #9D4EDD, #FF6F3C);
        color: #FFFFFF;
        transform: translateY(-2px);
        box-shadow:
            0 6px 20px rgba(157, 78, 221, 0.4),
            0 0 25px rgba(255, 111, 60, 0.3);
    }}

    /* Input DARK MODE */
    .stTextInput > div > div > input {{
        background: #2A2A40 !important;
        border: 2px solid #9D4EDD;
        border-radius: 12px;
        color: #FFFFFF !important;
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        padding: 1rem;
        box-shadow:
            0 4px 15px rgba(0,0,0, 0.3),
            0 0 15px rgba(157, 78, 221, 0.2);
        backdrop-filter: blur(10px);
    }}

    .stTextInput > div > div > input::placeholder {{
        color: #B0B0B0 !important;
        font-weight: 500;
    }}

    .stTextInput > div > div > input:focus {{
        border-color: #B3FF00;
        box-shadow:
            0 0 0 3px rgba(179, 255, 0, 0.3),
            0 6px 20px rgba(0,0,0, 0.4),
            0 0 25px rgba(179, 255, 0, 0.2);
        outline: none;
        transform: scale(1.02);
    }}

    .stTextInput label {{
        color: #FFFFFF !important;
        font-weight: 600;
    }}

    /* Sidebar DARK MODE GRIS AZULADO */
    .sidebar .sidebar-content {{
        background: #1E1E2E !important;
        border-right: 3px solid #B3FF00;
        box-shadow:
            8px 0 25px rgba(0,0,0, 0.6),
            0 0 20px rgba(179, 255, 0, 0.1);
        backdrop-filter: blur(20px);
    }}

    /* Forzar colores dark mode en todo el sidebar */
    section[data-testid="stSidebar"] {{
        background: #1E1E2E !important;
    }}

    section[data-testid="stSidebar"] > div {{
        background: #1E1E2E !important;
    }}

    /* Elementos del sidebar */
    .sidebar * {{
        background: transparent !important;
    }}

    .sidebar .sidebar-content h3 {{
        color: #B3FF00 !important;
        font-family: 'Playfair Display', serif;
        font-weight: 700;
        text-align: center;
        margin-bottom: 1rem;
        border-bottom: 2px solid #B3FF00;
        padding-bottom: 0.5rem;
        text-shadow: 0 0 10px rgba(179, 255, 0, 0.5);
        background: none;
    }}

    /* Selectbox DARK MODE CON ACENTOS NEÓN */
    .stSelectbox > div > div {{
        background: #1E1E2E !important;
        border: 2px solid #00F5D4;
        border-radius: 12px;
        color: #EAEAEA !important;
        box-shadow:
            0 6px 20px rgba(0,0,0, 0.4),
            0 0 15px rgba(0, 245, 212, 0.2);
        backdrop-filter: blur(15px);
    }}

    .stSelectbox > div > div > div {{
        color: #EAEAEA !important;
        font-weight: 600;
    }}

    .stSelectbox label {{
        color: #EAEAEA !important;
        font-weight: 700;
        font-size: 1.1rem;
    }}

    /* Texto activo del selectbox */
    .stSelectbox [data-value] {{
        color: #B3FF00 !important;
    }}

    /* Alertas SOFISTICADAS */
    div[data-testid="stAlert"] {{
        background: linear-gradient(135deg,
            rgba(151, 170, 173, 0.1),
            rgba(74, 102, 155, 0.05));
        border: 2px solid var(--success-color);
        border-radius: 8px;
        color: var(--text-primary);
        box-shadow: 0 4px 12px rgba(151, 170, 173, 0.2);
    }}

    /* Warning ELEGANTE */
    div[data-testid="stWarning"] {{
        background: linear-gradient(135deg,
            rgba(203, 179, 154, 0.2),
            rgba(203, 179, 154, 0.1));
        border: 2px solid var(--warning-color);
        border-radius: 8px;
        color: var(--text-primary);
        box-shadow: 0 4px 12px rgba(203, 179, 154, 0.3);
    }}

    /* Expandir REFINADO */
    .streamlit-expanderHeader {{
        background: linear-gradient(135deg, var(--accent-color), var(--primary-color));
        color: white !important;
        border-radius: 8px;
        font-weight: 600;
        font-family: 'Inter', sans-serif;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        box-shadow: 0 4px 12px rgba(74, 102, 155, 0.2);
        border: none;
    }}

    /* Dataframe VIBRANTE PROFESIONAL */
    .dataframe {{
        border: 3px solid #CBB39A;
        border-radius: 12px;
        background: linear-gradient(135deg,
            rgba(45, 74, 115, 0.9),
            rgba(90, 74, 115, 0.9)) !important;
        box-shadow:
            0 6px 20px rgba(74, 102, 155, 0.3),
            0 4px 12px rgba(151, 170, 173, 0.2);
        overflow: hidden;
        backdrop-filter: blur(10px);
    }}

    /* Tablas con fondo colorido */
    .stDataFrame {{
        background: linear-gradient(135deg,
            rgba(45, 74, 115, 0.8),
            rgba(90, 74, 115, 0.8)) !important;
    }}

    /* Headers de tabla */
    .stDataFrame th {{
        background: linear-gradient(135deg,
            rgba(191, 61, 61, 0.8),
            rgba(74, 102, 155, 0.8)) !important;
        color: white !important;
        font-weight: 600;
    }}

    /* Footer SOFISTICADO */
    .footer {{
        margin-top: 3rem;
        padding: 2rem;
        background: linear-gradient(135deg,
            var(--primary-color),
            var(--secondary-color));
        color: white;
        text-align: center;
        border-radius: 12px;
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        box-shadow:
            0 8px 24px rgba(74, 102, 155, 0.3),
            0 4px 8px rgba(0, 0, 0, 0.1);
    }}

    /* Animación suave */
    .main > div {{
        animation: fadeInUp 0.6s ease-out;
    }}

    @keyframes fadeInUp {{
        from {{
            opacity: 0;
            transform: translateY(20px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}

    /* Scrollbar ELEGANTE */
    ::-webkit-scrollbar {{
        width: 8px;
    }}

    ::-webkit-scrollbar-track {{
        background: var(--background);
    }}

    ::-webkit-scrollbar-thumb {{
        background: linear-gradient(45deg, var(--primary-color), var(--accent-color));
        border-radius: 4px;
    }}

    ::-webkit-scrollbar-thumb:hover {{
        background: linear-gradient(45deg, var(--secondary-color), var(--primary-color));
    }}
    </style>
    """

def get_plotly_theme():
    """Tema personalizado para gráficos Plotly"""
    return {
        'layout': {
            'colorway': COLOR_PALETTE['chart_colors'],
            'font': {
                'family': 'Inter, sans-serif',
                'color': COLOR_PALETTE['text_primary']
            },
            'paper_bgcolor': 'rgba(0,0,0,0)',
            'plot_bgcolor': 'rgba(0,0,0,0)',
            'title': {
                'font': {
                    'size': 20,
                    'color': COLOR_PALETTE['primary']
                }
            },
            'xaxis': {
                'gridcolor': '#E5E7EB',
                'linecolor': COLOR_PALETTE['text_secondary'],
                'tickfont': {'color': COLOR_PALETTE['text_secondary']}
            },
            'yaxis': {
                'gridcolor': '#E5E7EB',
                'linecolor': COLOR_PALETTE['text_secondary'],
                'tickfont': {'color': COLOR_PALETTE['text_secondary']}
            }
        }
    }

# Funciones helper para colores específicos
def get_satisfaction_color(score):
    """Devuelve color basado en score de satisfacción"""
    if score >= 4:
        return COLOR_PALETTE['success']
    elif score >= 3:
        return COLOR_PALETTE['warning']
    else:
        return COLOR_PALETTE['error']

def get_priority_color(time_hours):
    """Devuelve color basado en tiempo de resolución"""
    if time_hours <= 8:
        return COLOR_PALETTE['success']
    elif time_hours <= 24:
        return COLOR_PALETTE['warning']
    else:
        return COLOR_PALETTE['error']