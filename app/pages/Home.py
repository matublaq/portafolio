import textwrap
from utils import *

# ---------- Settings ----------
st.set_page_config(
    layout="wide",
    page_title="Matublaq",
    page_icon=":house:", 
    initial_sidebar_state="collapsed"
)

st.html(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap');

        /* paleta de colores */
        :root {
            --bg-dark: #1E1D19;
            --surface-1: #33322B;
            --surface-2: #413D2B;
            --olive: #6B6236;
            --gold-muted: #968532;
            --gold-main: #C0A520;
            --gold-bright: #EBC301;
            --text-main: #F5F3E7;
            --text-muted: #BFB99F;
        }

        /* Fondo general y tipografía */
        .stApp {
            background: radial-gradient(circle at 50% 0%, #2C2A22 0%, var(--bg-dark) 65%);
            font-family: 'Inter', sans-serif;
            color: var(--text-main);
        }

        /* Ocultar padding superior excesivo de Streamlit */
        .block-container {
            padding-top: 4rem !important;
            padding-bottom: 3rem !important;
            max-width: 1200px;
        }

        /* Divisores modernos con degradado */
        hr {
            border: none !important;
            height: 1px !important;
            background: linear-gradient(90deg, transparent, var(--gold-muted), transparent) !important;
            margin: 2rem 0 !important;
        }

        /* Hero / Encabezado */
        .hero-container {
            text-align: center;
            padding: 1rem 1rem 0.5rem 1rem;
        }

        .hero-badge {
            display: inline-block;
            padding: 6px 14px;
            border-radius: 999px;
            background-color: rgba(150, 133, 50, 0.14);
            border: 1px solid rgba(192, 165, 32, 0.35);
            color: var(--gold-bright);
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            margin-bottom: 1rem;
        }

        .hero-title {
            font-family: 'Space Grotesk', sans-serif;
            font-size: clamp(2rem, 4vw, 3rem);
            font-weight: 700;
            margin: 0;
            background: linear-gradient(135deg, var(--gold-bright) 0%, var(--gold-main) 60%, #E6D896 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            letter-spacing: -0.02em;
        }

        .hero-subtitle {
            color: var(--text-muted);
            font-size: 1rem;
            margin-top: 0.6rem;
            font-weight: 400;
        }

        /* Etiquetas de sección */
        .section-label {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 0.8rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            color: var(--gold-main);
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .section-label::before {
            content: "";
            display: inline-block;
            width: 8px;
            height: 8px;
            border-radius: 2px;
            background-color: var(--gold-bright);
        }

        /* Tarjetas para noticia principal */
        .feature-box {
            background: linear-gradient(180deg, rgba(65, 61, 43, 0.55) 0%, rgba(51, 50, 43, 0.65) 100%);
            border: 1px solid rgba(150, 133, 50, 0.28);
            border-radius: 16px;
            padding: 1.5rem;
            min-height: 220px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.2);
            backdrop-filter: blur(6px);
        }

        .feature-box h3 {
            font-family: 'Space Grotesk', sans-serif;
            color: var(--text-main);
            margin: 0 0 0.5rem 0;
            font-size: 1.25rem;
        }

        .feature-box p {
            color: var(--text-muted);
            font-size: 0.95rem;
            line-height: 1.6;
            margin: 0;
        }

        /* Grid de proyectos */
        .projects-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
            gap: 24px;
            margin: 10px 0 20px 0;
            width: 100%;
        }

        .project-card-link {
            text-decoration: none !important;
            display: block;
        }

        .project-card {
            width: 100%;
            height: 250px; /* Ligeramente más alta para dar aire a la imagen y al texto */
            border: 1px solid rgba(150, 133, 50, 0.35);
            border-radius: 16px;
            overflow: hidden;
            position: relative;
            background-color: var(--surface-1);
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.28);
            transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
        }

        .project-card:hover {
            transform: translateY(-6px);
            border-color: var(--gold-bright);
            box-shadow: 0 16px 36px rgba(0, 0, 0, 0.45), 0 0 0 1px rgba(235, 195, 1, 0.2);
        }

        .project-card img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            display: block;
            transition: transform 0.45s ease;
        }

        .project-card:hover img {
            transform: scale(1.06);
        }

        /* Degradado inferior en lugar de barra negra rígida */
        .project-card-overlay {
            position: absolute;
            inset: 0;
            /* Degradado un poco más alto para garantizar contraste de la descripción */
            background: linear-gradient(
                to top,
                rgba(24, 23, 18, 0.96) 0%,
                rgba(24, 23, 18, 0.72) 42%,
                rgba(24, 23, 18, 0.0) 100%
            );
            display: flex;
            flex-direction: column;
            justify-content: flex-end;
            padding: 18px 20px;
        }

        .project-card-title {
            color: #FFFFFF;
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 700;
            font-size: 1.15rem;
            letter-spacing: 0.01em;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        .project-card-desc {
            color: var(--text-muted); /* #BFB99F */
            font-family: 'Inter', sans-serif;
            font-size: 0.85rem;
            line-height: 1.4;
            margin-top: 6px;
            /* Limita la descripción a 2 líneas con puntos suspensivos si es muy larga */
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }

        .project-card:hover {
            transform: translateX(4px);
        }

        /* Paleta de colores (Footer) */
        .palette-grid {
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 10px;
            width: 100%;
            margin-top: 8px;
        }

        .palette-swatch {
            height: 38px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-family: monospace;
            font-size: 12px;
            font-weight: 600;
            border: 1px solid rgba(255, 255, 255, 0.08);
            box-shadow: 0 2px 6px rgba(0,0,0,0.2);
        }

        @media (max-width: 768px) {
            .palette-grid {
                grid-template-columns: repeat(3, 1fr);
            }
            .project-card {
                height: 220px;
            }
            .project-card-overlay {
                padding: 15px 16px;
            }
            .project-card-desc {
                font-size: 0.82rem;
            }
                }
    </style>
    """
)

# ---------- Home ----------
# --- Title, subtitle and introduction ---
st.markdown(
    """
    <div class="hero-container">
        <div class="hero-badge">100% Official Data &bull; Source included in every article</div>
        <h1 class="hero-title">Data-science applied to news</h1>
        <p class="hero-subtitle">Clear visualizations and rigorous analysis powered by verified public datasets.</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

# --- Main news ---
st.markdown('<div class="section-label">Featured Story</div>', unsafe_allow_html=True)

col1a, col2a = st.columns([1, 1.15], gap="large")
with col1a:
    st.markdown(
        """
        <div class="feature-box">
            <h3>Featured analysis headline</h3>
            <p>Here goes your main story text, key takeaway, and direct link to the official source dataset.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
with col2a:
    st.markdown(
        """
        <div class="feature-box" style="align-items: center; text-align: center;">
            <p style="color: #C0A520; font-weight: 500;">Chart container</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

# --- Projects ---
st.markdown('<div class="section-label">Explore Projects</div>', unsafe_allow_html=True)

def build_project_card(image, link, title, description):
    return textwrap.dedent(f"""\
        <a href="{link}" target="_self" class="project-card-link">
            <div class="project-card">
                <img src="{image}" alt="{title}">
                <div class="project-card-overlay">
                    <div class="project-card-title">
                        <span>{title}</span>
                    </div>
                    <div class="project-card-desc">{description}</div>
                </div>
            </div>
        </a>
    """).strip()

projects_data = [
    {
        "image": "/app/static/CO2_vehicle_contamination.png",
        "link": "EU_vehicle",
        "title": "EU vehicle",
        "description": "Analysis of European vehicle registrations, fuel types, and CO2 emissions across member states."
    },
    {
        "image": "/app/static/campo_project.jpeg",
        "link": "CampoProject",
        "title": "Campo",
        "description": "Satellite monitoring and agricultural data analysis of a 3,000-hectare field in Buenos Aires."
    },
    {
        "image": "/app/static/stockmarket.jpeg",
        "link": "StockMarket",
        "title": "Stock market",
        "description": "Financial market trends, inflation tracking, and historical performance indicators."
    },
]

cards_html = "".join(build_project_card(**p) for p in projects_data)
st.markdown(f'<div class="projects-grid">{cards_html}</div>', unsafe_allow_html=True)

st.divider()

# ---- Colors ----
st.markdown(
    """
    <div class="palette-grid">
        <div class="palette-swatch" style="background-color: #33322B; color: #F5F3E7;">#33322B</div>
        <div class="palette-swatch" style="background-color: #413D2B; color: #F5F3E7;">#413D2B</div>
        <div class="palette-swatch" style="background-color: #6B6236; color: #F5F3E7;">#6B6236</div>
        <div class="palette-swatch" style="background-color: #968532; color: #F5F3E7;">#968532</div>
        <div class="palette-swatch" style="background-color: #C0A520; color: #1E1D19;">#C0A520</div>
        <div class="palette-swatch" style="background-color: #EBC301; color: #1E1D19;">#EBC301</div>
    </div>
    """,
    unsafe_allow_html=True
)