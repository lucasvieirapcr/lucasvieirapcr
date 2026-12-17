"""Cores e utilidades comuns aos cards do perfil (paleta Gelo Elétrico, versão escura)."""

from html import escape

BG = "#0b1020"
CARD = "#10172c"
CARD2 = "#141c36"
BORDER = "#233052"
TEXT = "#e8ecff"
MUTED = "#8b95b8"
DIM = "#4a5578"
BLUE = "#5b6cff"
BLUE_DEEP = "#3b4dff"
CYAN = "#22c3e6"
AMBER = "#ffb020"
GREEN = "#3ddc97"

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', Menlo, monospace"


def esc(text):
    return escape(str(text), quote=True)


def wrap(text, width):
    """Quebra o texto em linhas de no máximo `width` caracteres."""
    lines, line = [], ""
    for word in text.split():
        if line and len(line) + 1 + len(word) > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    if line:
        lines.append(line)
    return lines


def svg(width, height, body, title, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img">\n'
        f"<title>{esc(title)}</title>\n<defs>{defs}</defs>\n{body}\n</svg>\n"
    )


def frame(width, height, radius=14):
    return (
        f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="{radius}" '
        f'fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>'
    )


def dots_pattern(pid="dots", color=BLUE, opacity=0.10, step=24):
    return (
        f'<pattern id="{pid}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1.1" fill="{color}" fill-opacity="{opacity}"/></pattern>'
    )
