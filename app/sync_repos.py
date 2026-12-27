# Este script hace pull (fetch + merge) o clona los repositorios de repos.txt
# e instala sus dependencias.

import os
import sys
import subprocess
from pathlib import Path

REPOS_FILE = Path(__file__).parent / "repos.txt"
DEFAULT_CACHE_DIR = Path(__file__).resolve().parent / "cache" / "ignore_repositorios"
CACHE_DIR = Path(os.environ.get("REPOS_CACHE_DIR", str(DEFAULT_CACHE_DIR)))
PAGES_DIR = Path(__file__).resolve().parent / "pages"
DEPTH = int(os.environ.get("GIT_CLONE_DEPTH", "1"))


def run(cmd, cwd=None):
    subprocess.run(cmd, cwd=cwd, check=True)


def safe_name_from_url(url: str) -> str:
    name = url.rstrip("/").split("/")[-1]
    if name.endswith(".git"):
        name = name[:-4]
    return name


def create_page_stub(name: str):
    """Crea una página puente que funciona localmente y dentro de Docker."""
    PAGES_DIR.mkdir(parents=True, exist_ok=True)
    stub_path = PAGES_DIR / f"{name}.py"

    stub_content = f'''import os
import sys
from pathlib import Path
import streamlit as st

app_dir = Path(__file__).resolve().parents[1]
default_cache_dir = app_dir / "cache" / "ignore_repositorios"
cache_dir = Path(os.environ.get("REPOS_CACHE_DIR", str(default_cache_dir)))
repo_dir = cache_dir / {name!r}

if not repo_dir.exists():
    st.error(f"El repositorio {{repo_dir.name}} no se encuentra sincronizado.")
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

    global_ns = {{
        "__file__": str(entry_file),
        "__name__": "__main__",
        "__package__": None,
    }}

    exec(compile(code, str(entry_file), "exec"), global_ns)
else:
    st.error(
        f"No se encontró un archivo de entrada en el repositorio {{repo_dir.name}}."
    )
'''

    stub_path.write_text(stub_content, encoding="utf-8")


def clone_or_pull(url: str):
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    name = safe_name_from_url(url)
    dest = CACHE_DIR / name

    # Evitar errores de propiedad de Git dentro de Docker.
    run(["git", "config", "--global", "--add", "safe.directory", str(dest)])

    if not dest.exists():
        run(["git", "clone", "--depth", str(DEPTH), url, str(dest)])
    else:
        # Actualizar el repositorio sin volver a clonarlo.
        run(["git", "-C", str(dest), "fetch", "--all", "--prune"])
        run(["git", "-C", str(dest), "pull", "--ff-only"])

    # Instalar las dependencias del repositorio, si tiene requirements.txt.
    sub_reqs = dest / "requirements.txt"
    if sub_reqs.exists():
        print(f"-> Instalando dependencias de {name} desde su requirements.txt...")
        run([
            sys.executable,
            "-m",
            "pip",
            "install",
            "--no-cache-dir",
            "-r",
            str(sub_reqs),
        ])

    # Crear o actualizar la página puente de Streamlit.
    create_page_stub(name)


def main():
    if not REPOS_FILE.exists():
        print(f"No existe {REPOS_FILE}")
        return

    urls = [
        line.strip()
        for line in REPOS_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    if not urls:
        print("repos.txt está vacío")
        return

    print(f"Sincronizando {len(urls)} repos en {CACHE_DIR} ...")

    for url in urls:
        print(f"- {url}")
        clone_or_pull(url)

    print("Sincronización y generación de páginas OK.")


if __name__ == "__main__":
    main()