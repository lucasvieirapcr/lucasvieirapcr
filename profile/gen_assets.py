"""Gera os SVGs fixos do perfil: cabeçalho, títulos, sobre, números, projetos e rodapé.

Uso: python profile/gen_assets.py
"""

from pathlib import Path

from theme import (AMBER, BG, BLUE, BLUE_DEEP, BORDER, CARD, CARD2, CYAN, DIM, GREEN,
                   MONO, MUTED, SANS, TEXT, dots_pattern, esc, frame, svg, wrap)

OUT = Path(__file__).parent
CHAR = 0.6  # largura média de um caractere monoespaçado, em em


def save(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("ok", name)


def typing_clip(cid, x, y, h, width, i, n, cycle):
    """Clip que 'digita' e 'apaga' a frase i de n, num ciclo de `cycle` segundos."""
    s, e = i / n, (i + 1) / n
    slot = e - s
    points = [(0.0, 0), (s, 0), (s + slot * 0.38, width), (e - slot * 0.12, width), (e, 0), (1.0, 0)]
    clean = []
    for t, v in points:
        t = round(t, 4)
        if clean and t <= clean[-1][0]:
            clean[-1] = (clean[-1][0], v)
            continue
        clean.append((t, v))
    kt = ";".join(f"{t:.4f}" for t, _ in clean)
    vals = ";".join(f"{v:.1f}" for _, v in clean)
    anim = f'<animate attributeName="width" dur="{cycle}s" repeatCount="indefinite" keyTimes="{kt}" values="{vals}"/>'
    clip = f'<clipPath id="{cid}"><rect x="{x}" y="{y}" height="{h}" width="0">{anim}</rect></clipPath>'
    cursor_vals = ";".join(f"{x + v:.1f}" for _, v in clean)
    cursor_anim = f'<animate attributeName="x" dur="{cycle}s" repeatCount="indefinite" keyTimes="{kt}" values="{cursor_vals}"/>'
    return clip, cursor_anim


# ---------------------------------------------------------------- cabeçalho
def header():
    w, h = 1200, 360
    phrases = [
        "transformo dados em decisões",
        "automatizo o que se repete",
        "modelos, painéis e agentes de IA",
    ]
    cycle = 15
    px, py, fs = 112, 236, 20
    defs = [
        dots_pattern("dots", BLUE, 0.12, 26),
        f'<radialGradient id="g1" cx=".14" cy=".15" r=".6"><stop offset="0" stop-color="{BLUE_DEEP}" stop-opacity=".38"/>'
        f'<stop offset="1" stop-color="{BLUE_DEEP}" stop-opacity="0"/></radialGradient>',
        f'<radialGradient id="g2" cx=".9" cy=".95" r=".5"><stop offset="0" stop-color="{CYAN}" stop-opacity=".22"/>'
        f'<stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>',
        f'<linearGradient id="nm" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/>'
        f'<stop offset=".55" stop-color="{BLUE}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>',
        '<clipPath id="rv"><rect x="0" y="0" width="0" height="360">'
        '<animate attributeName="width" from="0" to="680" dur="1.2s" begin=".2s" fill="freeze" '
        'calcMode="spline" keyTimes="0;1" keySplines=".2 .7 .2 1"/></rect></clipPath>',
        "<style>@keyframes bl{50%{opacity:0}} .cur{animation:bl 1s steps(1) infinite}"
        "@keyframes pu{0%,100%{opacity:1}50%{opacity:.35}} .pu{animation:pu 2s ease-in-out infinite}</style>",
    ]
    typed = []
    for i, ph in enumerate(phrases):
        width = len(ph) * fs * CHAR + 4
        clip, cur = typing_clip(f"ty{i}", px, py - fs, fs + 10, width, i, len(phrases), cycle)
        defs.append(clip)
        typed.append(
            f'<text x="{px}" y="{py}" clip-path="url(#ty{i})" font-family="{MONO}" font-size="{fs}" '
            f'fill="{TEXT}">{esc(ph)}</text>'
            f'<rect class="cur" x="{px}" y="{py - fs + 3}" width="10" height="{fs}" fill="{CYAN}" opacity="0">'
            f'{cur}<animate attributeName="opacity" dur="{cycle}s" repeatCount="indefinite" '
            f'keyTimes="0;{i / len(phrases):.4f};{(i + 1) / len(phrases):.4f};1" values="0;1;0;0" calcMode="discrete"/></rect>'
        )

    code = [
        [("import", BLUE), (" pandas ", TEXT), ("as", BLUE), (" pd", TEXT)],
        [("from", BLUE), (" sklearn.ensemble ", TEXT), ("import", BLUE)],
        [("    RandomForestClassifier", CYAN)],
        [],
        [("df", TEXT), (" = pd.read_sql(", MUTED), ("consulta", AMBER), (", conn)", MUTED)],
        [("modelo", TEXT), (" = RandomForestClassifier()", MUTED)],
        [("modelo", TEXT), (".fit(X, y)", MUTED)],
        [("# resultado: Power BI + Teams", DIM)],
    ]
    tx, ty, tw, th = 712, 58, 440, 250
    term = [
        f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="12" fill="{BG}" fill-opacity=".88" stroke="{BORDER}"/>',
        f'<rect x="{tx}" y="{ty}" width="{tw}" height="34" rx="12" fill="{CARD2}"/>',
        f'<rect x="{tx}" y="{ty + 22}" width="{tw}" height="12" fill="{CARD2}"/>',
        f'<circle cx="{tx + 20}" cy="{ty + 17}" r="5.5" fill="#ff5f57"/>',
        f'<circle cx="{tx + 38}" cy="{ty + 17}" r="5.5" fill="#febc2e"/>',
        f'<circle cx="{tx + 56}" cy="{ty + 17}" r="5.5" fill="#28c840"/>',
        f'<text x="{tx + tw / 2}" y="{ty + 22}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">lucas@dados: ~/analise.py</text>',
    ]
    for n, parts in enumerate(code):
        y = ty + 62 + n * 23
        spans = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in parts)
        term.append(
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".2s" begin="{0.9 + n * 0.35:.2f}s" fill="freeze"/>'
            f'<text x="{tx + 18}" y="{y}" font-family="{MONO}" font-size="12" fill="{DIM}">{n + 1}</text>'
            f'<text x="{tx + 42}" y="{y}" font-family="{MONO}" font-size="13.5" xml:space="preserve">{spans}</text></g>'
        )

    body = f"""
<rect width="{w}" height="{h}" rx="16" fill="{BG}"/>
<rect width="{w}" height="{h}" rx="16" fill="url(#g1)"/>
<rect width="{w}" height="{h}" rx="16" fill="url(#g2)"/>
<rect width="{w}" height="{h}" rx="16" fill="url(#dots)"/>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="none" stroke="{BORDER}"/>
<circle class="pu" cx="58" cy="62" r="5" fill="{GREEN}"/>
<text x="72" y="67" font-family="{MONO}" font-size="13" fill="{MUTED}">~/lucasvieirapcr · online · Brasília, DF</text>
<text x="52" y="152" clip-path="url(#rv)" font-family="{SANS}" font-weight="800" font-size="80" fill="url(#nm)" letter-spacing="-1">Lucas Vieira</text>
<text x="54" y="192" font-family="{MONO}" font-size="14" fill="{CYAN}" letter-spacing="2.2">DADOS · AUTOMAÇÃO · CIÊNCIA DE DADOS · IA</text>
<text x="54" y="{py}" font-family="{MONO}" font-size="{fs}" font-weight="700" fill="{GREEN}">›</text>
<text x="78" y="{py}" font-family="{MONO}" font-size="{fs}" fill="{AMBER}">$</text>
{''.join(typed)}
<text x="54" y="300" font-family="{MONO}" font-size="12" fill="{MUTED}" letter-spacing="1.6">PYTHON · SQL · R · POWER BI · MACHINE LEARNING · IA GENERATIVA</text>
{''.join(term)}
"""
    return svg(w, h, body, "Lucas Vieira: dados, automação, ciência de dados e IA", "".join(defs))


# ---------------------------------------------------------------- títulos
def title(num, cmd, label):
    w, h = 880, 56
    body = f"""
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" fill="{CARD}" stroke="{BORDER}"/>
<rect x="1" y="10" width="4" height="{h - 20}" rx="2" fill="{BLUE}"/>
<text x="24" y="34" font-family="{MONO}" font-size="15" fill="{BLUE}" font-weight="700">{num}</text>
<text x="60" y="34" font-family="{MONO}" font-size="16" fill="{GREEN}">lucas@dados<tspan fill="{MUTED}">:~$</tspan> <tspan fill="{TEXT}" font-weight="700">{esc(cmd)}</tspan></text>
<rect class="cur" x="{60 + (len('lucas@dados:~$ ') + len(cmd)) * 16 * CHAR + 4:.0f}" y="21" width="9" height="17" fill="{CYAN}"/>
<text x="{w - 24}" y="34" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}" letter-spacing="2.5">{esc(label.upper())}</text>
"""
    style = "<style>@keyframes bl{50%{opacity:0}} .cur{animation:bl 1.1s steps(1) infinite}</style>"
    return svg(w, h, body, f"{num} / {label}", style)


# ---------------------------------------------------------------- sobre
def about():
    w = 880
    text = ("Bacharel em Ciência da Computação (UDF) e estudante de Ciência de Dados (Estácio), "
            "com mais de 2 anos trabalhando com dados. Faço análises estatísticas e modelos com "
            "Python, R e SQL, construo pipelines de ETL, automações e agentes de IA, e entrego o "
            "resultado pronto para quem decide: relatório, painel, API ou um fluxo que roda sozinho.")
    lines = wrap(text, 90)
    rows = [
        ("hoje", "Alldax Contabilidade (Grupo 3SA) · dados e automação"),
        ("também", "cofundador da String System · IA para clínicas"),
        ("antes", "GEAP Saúde · Databricks, SQL Server, Flask e IA"),
        ("foco", "ciência de dados, engenharia de dados e IA aplicada"),
    ]
    y0 = 52
    h = y0 + len(lines) * 28 + 36 + len(rows) * 30 + 34
    parts = [frame(w, h, 14)]
    for i, ln in enumerate(lines):
        parts.append(f'<text x="40" y="{y0 + i * 28}" font-family="{SANS}" font-size="18" fill="{TEXT}">{esc(ln)}</text>')
    ly = y0 + len(lines) * 28 + 4
    parts.append(f'<line x1="40" y1="{ly}" x2="{w - 40}" y2="{ly}" stroke="{BORDER}"/>')
    parts.append(f'<line x1="40" y1="{ly}" x2="40" y2="{ly}" stroke="{BLUE}" stroke-width="2">'
                 f'<animate attributeName="x2" from="40" to="{w - 40}" dur="1.6s" begin=".3s" fill="freeze"/></line>')
    for i, (k, v) in enumerate(rows):
        y = ly + 40 + i * 30
        parts.append(
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".3s" begin="{0.5 + i * 0.25:.2f}s" fill="freeze"/>'
            f'<text x="40" y="{y}" font-family="{MONO}" font-size="15" fill="{CYAN}">▸ {esc(k)}</text>'
            f'<text x="170" y="{y}" font-family="{MONO}" font-size="15" fill="{TEXT}">{esc(v)}</text></g>'
        )
    return svg(w, h, "\n".join(parts), "Sobre: " + text)


# ---------------------------------------------------------------- números
def highlights():
    w, h = 880, 176
    tiles = [
        ("2+", "anos com dados", "GEAP, Telebrás e Alldax", BLUE),
        ("3.300+", "municípios", "integrados no Emitte", CYAN),
        ("R$ 100 mil", "por mês", "faturados pelo Emitte", AMBER),
        ("48/48", "webhooks duplicados", "barrados no teste do Hub", GREEN),
    ]
    tw, gap = 205, 13
    parts = []
    for i, (num, label, sub, color) in enumerate(tiles):
        x = 1 + i * (tw + gap)
        parts.append(
            f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{0.2 + i * 0.2:.1f}s" fill="freeze"/>'
            f'<rect x="{x}" y="1" width="{tw}" height="{h - 2}" rx="12" fill="{CARD}" stroke="{BORDER}"/>'
            f'<rect x="{x}" y="1" width="{tw}" height="4" rx="2" fill="{color}"/>'
            f'<text x="{x + 20}" y="72" font-family="{SANS}" font-weight="800" font-size="{36 if len(num) < 7 else 30}" fill="{TEXT}">{esc(num)}</text>'
            f'<text x="{x + 20}" y="104" font-family="{MONO}" font-size="13" fill="{color}" letter-spacing="1.2">{esc(label.upper())}</text>'
            f'<text x="{x + 20}" y="134" font-family="{SANS}" font-size="14" fill="{MUTED}">{esc(sub)}</text></g>'
        )
    return svg(w, h, "\n".join(parts), "Números: " + "; ".join(f"{a} {b} ({c})" for a, b, c, _ in tiles))


# ---------------------------------------------------------------- projetos
STATUS = {
    "PÚBLICO": GREEN,
    "NO AR": CYAN,
    "EM PRODUÇÃO": AMBER,
    "PORTFÓLIO": BLUE,
}


def project(tag, name, status, metric, desc, chips):
    w, h = 600, 330
    sc = STATUS[status]
    defs = (f'<radialGradient id="gl" cx=".9" cy="0" r=".8"><stop offset="0" stop-color="{BLUE_DEEP}" stop-opacity=".22"/>'
            f'<stop offset="1" stop-color="{BLUE_DEEP}" stop-opacity="0"/></radialGradient>')
    parts = [frame(w, h, 16), f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" fill="url(#gl)"/>',
             f'<rect x="28" y="1" width="70" height="3" rx="1.5" fill="{BLUE}"/>']
    parts.append(f'<text x="30" y="52" font-family="{MONO}" font-size="13" fill="{CYAN}" letter-spacing="2.4">{esc(tag)}</text>')
    pw = len(status) * 13 * CHAR + 40
    parts.append(f'<rect x="{w - 28 - pw:.0f}" y="30" width="{pw:.0f}" height="30" rx="15" fill="{sc}" fill-opacity=".12" stroke="{sc}" stroke-opacity=".55"/>'
                 f'<circle cx="{w - 28 - pw + 16:.0f}" cy="45" r="4.5" fill="{sc}"/>'
                 f'<text x="{w - 28 - pw + 28:.0f}" y="50" font-family="{MONO}" font-size="13" font-weight="700" fill="{sc}">{esc(status)}</text>')
    parts.append(f'<text x="28" y="106" font-family="{SANS}" font-weight="800" font-size="36" fill="{TEXT}">{esc(name)}</text>')
    if metric:
        mw = len(metric) * 13 * CHAR + 26
        parts.append(f'<rect x="28" y="124" width="{mw:.0f}" height="28" rx="8" fill="{AMBER}" fill-opacity=".1" stroke="{AMBER}" stroke-opacity=".5"/>'
                     f'<text x="41" y="143" font-family="{MONO}" font-size="13" font-weight="700" fill="{AMBER}">{esc(metric)}</text>')
    dy = 190 if metric else 156
    for i, ln in enumerate(wrap(desc, 50)[:3]):
        parts.append(f'<text x="28" y="{dy + i * 27}" font-family="{SANS}" font-size="19" fill="{MUTED}">{esc(ln)}</text>')
    x = 28
    for c in chips:
        cw = len(c) * 13 * CHAR + 26
        parts.append(f'<rect x="{x:.0f}" y="{h - 58}" width="{cw:.0f}" height="30" rx="15" fill="{BLUE}" fill-opacity=".1" stroke="{BLUE}" stroke-opacity=".45"/>'
                     f'<text x="{x + 13:.0f}" y="{h - 38}" font-family="{MONO}" font-size="13" fill="{TEXT}">{esc(c)}</text>')
        x += cw + 10
    return svg(w, h, "\n".join(parts), f"{name}: {desc}", defs)


PROJECTS = {
    "project-hub.svg": ("ENGENHARIA DE DADOS", "Hub de Integração", "PÚBLICO", "0 eventos perdidos",
                        "Carga incremental de 3 APIs, webhooks com HMAC e arquivos por SFTP com quarentena, com MERGE idempotente no Oracle 23ai.",
                        ["Oracle", "PL/SQL", "Python", "Docker"]),
    "project-emitte.svg": ("SAAS FISCAL · NFS-E", "Emitte", "EM PRODUÇÃO", "R$ 100 mil por mês",
                           "Emissão de NFS-e em mais de 3.300 municípios, com fila de lotes, trilha de auditoria (LGPD) e API para integradores.",
                           ["TypeScript", "PostgreSQL", "Stripe"]),
    "project-relatorio.svg": ("ESTATÍSTICA · R", "Relatório automático", "PÚBLICO", "IC 95% · Weibull",
                              "PDF que se escreve sozinho: lê a API do IBGE, ajusta os modelos e gera uma versão nova todo mês.",
                              ["R", "knitr", "LaTeX", "Docker"]),
    "project-lc123.svg": ("IA GENERATIVA · RAG", "Assistente LC 123", "PÚBLICO", "100% na recuperação",
                          "Tira dúvidas sobre o Simples Nacional citando o artigo da lei e recusa quando a lei não responde.",
                          ["Python", "RAG", "BM25", "FastAPI"]),
    "project-fantasma.svg": ("FINANÇAS PESSOAIS", "Fantasma na Fatura", "NO AR", "",
                             "Compara a sua inflação pessoal com o IPCA e encontra as assinaturas recorrentes escondidas no extrato.",
                             ["Python", "FastAPI", "MCP"]),
    "project-dados-brasil.svg": ("DADOS PÚBLICOS · API", "Dados do Brasil", "NO AR", "",
                                 "API e servidor MCP com dados oficiais do Banco Central e do IBGE, conferidos com a Calculadora do Cidadão.",
                                 ["JavaScript", "API", "MCP"]),
    "project-simulador.svg": ("TRIBUTÁRIO · CBS/IBS", "Simulador da Reforma", "NO AR", "",
                              "Simula a CBS e o IBS de 2026 a 2033 para empresas do Lucro Presumido e do Simples Nacional.",
                              ["JavaScript", "API", "MCP"]),
    "project-inadimplencia.svg": ("MACHINE LEARNING", "Previsão de inadimplência", "PORTFÓLIO", "",
                                  "Análise exploratória, seleção de variáveis e Random Forest para apontar quem tem mais risco de não pagar.",
                                  ["Python", "Pandas", "Scikit-Learn"]),
}


# ---------------------------------------------------------------- rodapé
def footer():
    w, h = 1200, 170
    defs = (f'<linearGradient id="wv" x1="0" x2="1"><stop offset="0" stop-color="{BLUE_DEEP}"/>'
            f'<stop offset="1" stop-color="{CYAN}"/></linearGradient>'
            "<style>@keyframes bl{50%{opacity:0}} .cur{animation:bl 1s steps(1) infinite}</style>")
    wave1 = "M0 110 C 200 80, 400 140, 600 110 S 1000 80, 1200 105 V170 H0 Z"
    wave2 = "M0 125 C 250 150, 450 95, 700 120 S 1050 150, 1200 120 V170 H0 Z"
    body = f"""
<text x="600" y="52" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{MUTED}"><tspan fill="{GREEN}">✓ pipeline ok</tspan> · <tspan fill="{TEXT}" font-weight="700">obrigado pela visita</tspan></text>
<rect class="cur" x="758" y="40" width="8" height="15" fill="{CYAN}"/>
<path d="{wave1}" fill="url(#wv)" fill-opacity=".35"><animate attributeName="d" dur="8s" repeatCount="indefinite" values="{wave1};{wave2};{wave1}"/></path>
<path d="{wave2}" fill="url(#wv)" fill-opacity=".75"><animate attributeName="d" dur="8s" repeatCount="indefinite" values="{wave2};{wave1};{wave2}"/></path>
"""
    return svg(w, h, body, "Obrigado pela visita", defs)


def main():
    save("header.svg", header())
    titles = {
        "title-about.svg": ("01", "whoami", "Sobre"),
        "title-numbers.svg": ("02", "cat numeros.txt", "Em números"),
        "title-projects.svg": ("03", "ls projetos/", "Projetos em destaque"),
        "title-more.svg": ("04", "ls automacoes/", "Automação, IA e BI"),
        "title-stack.svg": ("05", "cat stack.txt", "Tecnologias"),
        "title-stats.svg": ("06", "git log --stat", "Atividade"),
        "title-contact.svg": ("07", "contato --enviar", "Contato"),
    }
    for name, args in titles.items():
        save(name, title(*args))
    save("about-card.svg", about())
    save("numbers.svg", highlights())
    for name, args in PROJECTS.items():
        save(name, project(*args))
    save("footer.svg", footer())


if __name__ == "__main__":
    main()
