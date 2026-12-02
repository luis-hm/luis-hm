"""Gera assets/terminal-{light,dark}.svg: um terminal (estático ou animado, veja ANIMATE).

Edite PROJECTS/STACK e rode: python3 scripts/terminal.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

PROJECTS = [  # (pasta, descrição, stack, cor da pasta: claro, escuro), cores do banner antigo
    ("lumi/", "jogo educativo infantil", "Next.js · TypeScript", "#CE2C31", "#FF6369"),
    ("varal/", "boletos e Pix da família", "Django · Celery · Next.js", "#9A5B00", "#F5A524"),
    ("raiox/", "ML em tráfego cifrado", "PyTorch · FastAPI · Next.js", "#3451B2", "#7B93FF"),
    ("fitsync/", "treinos e evolução de alunos", "Django REST · Next.js", "#12704B", "#3DD68C"),
    ("certame/", "licitações abertas do PNCP", "NestJS · Prisma · BullMQ", "#C2298A", "#F57BC5"),
    ("lynko/", "encurtador de URL via API", "NestJS · Prisma · PostgreSQL", "#0B6E6E", "#2EC4C4"),
]
STACK = [
    ("back", "Python  Django REST  FastAPI  NestJS  Prisma"),
    ("front", "TypeScript  React  Next.js  Tailwind"),
    ("infra", "PostgreSQL  Redis  Docker"),
]
THEMES = {
    "light": dict(page="#ffffff", win="#f6f8fa", border="#d0d7de", bar="#eaeef2", text="#1f2328",
                  muted="#59636e", prompt="#1a7f37", label="#9A5B00", proj=3),
    "dark": dict(page="#0d1117", win="#161b22", border="#30363d", bar="#21262d", text="#e6edf3",
                 muted="#8d96a0", prompt="#3fb950", label="#F5A524", proj=4),
}
W, LH, FS, X0 = 880, 26, 15, 32   # largura, altura de linha, fonte, margem
COL_DESC, COL_STACK, COL_ITEMS = 150, 450, 110
ANIMATE = False  # True: digita uma vez e para; False: imagem estática
TYPE, OUT, PAUSE = 0.07, 0.09, 0.5  # segundos por tecla, por linha de saída, entre comandos


ANIM_CSS = """  .o { opacity: 0; animation: on 0.01s steps(1) forwards; }
  .cur { animation: on 0.01s steps(1) forwards, blink 1.1s steps(1) infinite; opacity: 0; }
  @keyframes on { to { opacity: 1; } }
  @keyframes blink { 0% { opacity: 1; } 50% { opacity: 0; } }
"""


def build(theme: str) -> str:
    c = THEMES[theme]
    body, t, y = [], 0.6, 76

    def show(delay):  # classe + atraso para aparecer
        return f'class="o" style="animation-delay:{delay:.2f}s"'

    def command(cmd):
        nonlocal t, y
        chars = "".join(f'<tspan {show(t + i * TYPE)}>{escape(ch)}</tspan>' for i, ch in enumerate(cmd))
        body.append(f'<text x="{X0}" y="{y}"><tspan fill="{c["prompt"]}" {show(t)}>$ </tspan>{chars}</text>')
        t += len(cmd) * TYPE + 0.25
        y += LH

    def line(*cells):  # cells: (x, texto, cor, peso)
        nonlocal t, y
        parts = "".join(f'<text x="{x}" y="{y}" fill="{col}" font-weight="{wt}" {show(t)}>{escape(s)}</text>'
                        for x, s, col, wt in cells)
        body.append(parts)
        t += OUT
        y += LH

    command("whoami")
    body.append(f'<text x="{X0}" y="{y}" {show(t)}><tspan font-weight="700">Luis Felipe</tspan> — Full Stack Developer</text>')
    t += OUT; y += LH
    line((X0, "Engenharia de Software @ UFC · Russas, CE", c["muted"], 400))
    t += PAUSE; y += LH * 0.6

    command("ls ~/projetos")
    for folder, desc, stack, light, dark in PROJECTS:
        line((X0, folder, light if theme == "light" else dark, 700),
             (X0 + COL_DESC, desc, c["text"], 400), (X0 + COL_STACK, stack, c["muted"], 400))
    t += PAUSE; y += LH * 0.6

    command("cat stack.txt")
    for label, items in STACK:
        line((X0, label, c["label"], 700), (X0 + COL_ITEMS, items, c["text"], 400))
    t += PAUSE; y += LH * 0.6

    body.append(f'<text x="{X0}" y="{y}" {show(t)}><tspan fill="{c["prompt"]}">$ </tspan>'
                f'<tspan class="cur" style="animation-delay:{t:.2f}s,{t:.2f}s">█</tspan></text>')
    h = int(y + 30)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" fill="{c["text"]}">
<title>Terminal: whoami, projetos (Lumi, Varal, Raio-X, FitSync, Certame, Lynko) e stack de Luis Felipe</title>
<style>
  text {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; font-size: {FS}px; white-space: pre; }}
{ANIM_CSS if ANIMATE else ""}</style>
<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="12" fill="{c["win"]}" stroke="{c["border"]}"/>
<path d="M0.5 40 V12.5 a12 12 0 0 1 12 -12 H{W - 12.5} a12 12 0 0 1 12 12 V40 Z" fill="{c["bar"]}"/>
<line x1="0.5" y1="40" x2="{W - 0.5}" y2="40" stroke="{c["border"]}"/>
<circle cx="24" cy="20.5" r="6" fill="#ff5f57"/><circle cx="44" cy="20.5" r="6" fill="#febc2e"/><circle cx="64" cy="20.5" r="6" fill="#28c840"/>
<text x="{W / 2}" y="25" text-anchor="middle" fill="{c["muted"]}" style="font-size:13px">luis@russas: ~</text>
{chr(10).join(body)}
</svg>
'''


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for theme in THEMES:
        (out / f"terminal-{theme}.svg").write_text(build(theme), encoding="utf-8")
        print(f"assets/terminal-{theme}.svg")
