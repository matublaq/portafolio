import os
import sys
from pathlib import Path
import streamlit as st

app_dir = Path(__file__).resolve().parents[1]
default_cache_dir = app_dir / "cache" / "ignore_repositorios"
cache_dir = Path(os.environ.get("REPOS_CACHE_DIR", str(default_cache_dir)))
repo_dir = cache_dir / 'CampoProject'

if not repo_dir.exists():
    st.error(f"El repositorio {repo_dir.name} no se encuentra sincronizado.")
    st.stop()

# Agregar el directorio al PATH de Python para resolver importaciones internas.
sys.path.insert(0, str(repo_dir))

# Buscar el archivo de entrada principal del repositorio.
entry_files = ["streamlit_app.py", "app.py", "main.py"]
entry_file = next(
    (repo_dir / filename for filename in entry_files
     if (repo_dir / filename).exists()),
    None,
)

if entry_file:
    # Permitir que funcionen las rutas relativas a archivos del repositorio.
    os.chdir(str(repo_dir))

    with open(entry_file, "r", encoding="utf-8") as f:
        code = f.read()

    global_ns = {
        "__file__": str(entry_file),
        "__name__": "__main__",
        "__package__": None,
    }

    exec(compile(code, str(entry_file), "exec"), global_ns)
else:
    st.error(
        f"No se encontró un archivo de entrada en el repositorio {repo_dir.name}."
    )
