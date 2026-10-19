"""Constantes globales, semilla y paleta institucional (azul marino y grises).

Centralizar aquí garantiza reproducibilidad: un único punto de control para la
semilla y la estética. Importado por todos los módulos que generan aleatoriedad
o figuras.
"""
from __future__ import annotations

# --- Reproducibilidad ---------------------------------------------------------
SEED: int = 20260615
"""Semilla global. Todo proceso estocástico la deriva de aquí."""

# --- paleta institucional (azul marino y grises), fondo blanco ------------------------
# Equivalencias sobrias (azul marino y grises) de los colores de Okabe & Ito (2008).
OKABE_ITO = {
    "black":        "#000000",
    "orange":       "#8C8C8C",
    "sky_blue":     "#9AACC2",
    "bluish_green": "#4F6D8F",
    "yellow":       "#B8AE9C",
    "blue":         "#1F3A5F",
    "vermillion":   "#3F3F3F",
    "reddish_purple": "#8A7D72",
    "grey":         "#999999",
}
OKABE_ITO_CYCLE = [
    "#8C8C8C", "#9AACC2", "#4F6D8F", "#B8AE9C",
    "#1F3A5F", "#3F3F3F", "#8A7D72", "#000000",
]
FIGURE_FACECOLOR = "#FFFFFF"
AXES_FACECOLOR = "#FFFFFF"

# --- Parámetros por defecto del modelo ---------------------------------------
DEFAULT_ALPHA_FLOOR: float = 0.12
"""Piso de orness defensivo al que converge el adaptativo en estrés máximo."""

DEFAULT_LAMBDA: float = 0.85
"""Intensidad de la modulación adaptativa (0 = estático, 1 = máxima reacción)."""

DEFAULT_TOP_N: int = 10
"""Número de activos en la cartera por defecto."""

TRADING_DAYS: int = 252
"""Días de negociación por año (anualización)."""


def apply_mpl_style() -> None:
    """Aplica el estilo de figuras de la tesis (azul marino y grises, fondo blanco).

    Seguro de llamar aunque matplotlib no esté instalado (no-op silencioso).
    """
    try:
        import matplotlib as mpl
        from cycler import cycler
    except Exception:  # pragma: no cover - matplotlib opcional
        return
    mpl.rcParams.update({
        "figure.facecolor": FIGURE_FACECOLOR,
        "axes.facecolor": AXES_FACECOLOR,
        "savefig.facecolor": FIGURE_FACECOLOR,
        "axes.prop_cycle": cycler(color=OKABE_ITO_CYCLE),
        "axes.grid": True,
        "grid.color": "#DDDDDD",
        "grid.linewidth": 0.6,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "font.size": 11,
        "figure.dpi": 110,
        "savefig.dpi": 300,
    })
