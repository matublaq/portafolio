from utils import *

# ---------- Settings ----------
st.set_page_config(
    page_title="Matublaq",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.html(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap');

        /* Hacer transparente la franja nativa de Streamlit (toolbarMode = "minimal") */
        header[data-testid="stHeader"] {
            background: transparent !important;
            z-index: 1000;
            pointer-events: none; /* Permite hacer clic en tu header aunque estén cerca */
        }
        header[data-testid="stHeader"] button,
        header[data-testid="stHeader"] a {
            pointer-events: auto; /* Mantiene clicable el menú de 3 puntos */
        }

        hr {
            border-color: #968532 !important;
            margin: 0px;
            padding: 0px;
        }
    </style>
    """
)

# ---------- pages ----------
home_page = st.Page("pages/Home.py", title="Home", icon="🏠")
campo_page = st.Page("pages/CampoProject.py", title="Farm", icon="🌾")
EU_vehicle = st.Page("pages/EU_vehicle.py", title="EU vehicle")
inflation_page = st.Page("pages/StockMarket.py", title="StockMarket", icon="📈")
matipage_page = st.Page("pages/MatiPage.py", title="Mati page")

# --- nav ---
nav = st.navigation(
    {
        "HOME": [home_page],
        "Base de datos": [inflation_page, campo_page, EU_vehicle, matipage_page]
    },
    position="hidden"
)

# ---------- Header fijo ----------
st.markdown(
    """
    <style>
        .fixed-header {
            position: fixed;
            top: 0.75rem;
            left: 50%;
            transform: translateX(-50%);
            width: min(calc(100% - 3rem), 1200px);
            z-index: 999;
            height: 3.6rem;

            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 1.5rem;

            background-color: rgba(51, 50, 43, 0.72);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);

            border: 1px solid rgba(192, 165, 32, 0.28);
            border-radius: 14px;
            box-shadow: 0 8px 28px rgba(0, 0, 0, 0.35);
            box-sizing: border-box;
            transition: border-color 0.25s ease, background-color 0.25s ease;
        }

        .fixed-header:hover {
            border-color: rgba(235, 195, 1, 0.48);
            background-color: rgba(51, 50, 43, 0.85);
        }

        /* Marca / Logo a la izquierda */
        .header-link {
            text-decoration: none !important;
            display: inline-flex;
            align-items: baseline;
            gap: 14px;
            cursor: pointer;
        }

        .main-title {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.25rem;
            font-weight: 700;
            color: #EBC301;
            letter-spacing: -0.01em;
            line-height: 1;
            transition: color 0.2s ease;
        }

        .sub-title {
            font-family: 'Inter', sans-serif;
            font-size: 0.78rem;
            color: #BFB99F;
            line-height: 1;
            letter-spacing: 0.01em;
        }

        .header-link:hover .main-title {
            color: #FFF2A6 !important;
        }

        /* Enlaces de navegación a la derecha */
        .header-nav {
            display: flex;
            align-items: center;
            gap: 20px;
            font-family: 'Inter', sans-serif;
            font-size: 0.86rem;
            font-weight: 500;
        }

        .header-nav a {
            color: #F5F3E7 !important;
            text-decoration: none !important;
            padding: 6px 10px;
            border-radius: 8px;
            transition: color 0.2s ease, background-color 0.2s ease;
        }

        .header-nav a:hover {
            color: #EBC301 !important;
            background-color: rgba(192, 165, 32, 0.14);
        }

        /* Ajuste del contenido para que no quede tapado por el header */
        .block-container {
            padding-top: 5.5rem !important;
        }

        /* Responsive para pantallas pequeñas */
        @media (max-width: 768px) {
            .fixed-header {
                width: calc(100% - 1.5rem);
                padding: 0 1rem;
            }
            .sub-title {
                display: none;
            }
            .header-nav {
                gap: 8px;
                font-size: 0.78rem;
            }
            .header-nav a {
                padding: 5px 6px;
            }
        }
    </style>

    <div class="fixed-header">
        <a href="/" target="_self" class="header-link">
            <span class="main-title">Data News</span>
            <span class="sub-title">Data science applied to news</span>
        </a>
        <nav class="header-nav">
            <a href="EU_vehicle" target="_self">EU Vehicle</a>
            <a href="CampoProject" target="_self">Farm</a>
            <a href="StockMarket" target="_self">Stock Market</a>
        </nav>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------- Ejecutar el enrutador ----------
nav.run()