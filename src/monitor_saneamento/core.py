"""Núcleo do Monitor de Saneamento: índice composto e alertas por limiar.

Índice = água 40% + esgoto 40% + (100 - perdas) 20%. Limiares ilustrativos;
dados oficiais vêm da concessionária/órgãos públicos (SNIS/ANA no Brasil).
"""

DEMO_BAIRROS = [
    {'name': 'Centro', 'water': 99.2, 'sewage': 96.5, 'losses': 18.0, 'alerts': 0},
    {'name': 'Jardim Aurora', 'water': 97.8, 'sewage': 88.1, 'losses': 24.5, 'alerts': 1},
    {'name': 'Vila Esperança', 'water': 91.4, 'sewage': 64.2, 'losses': 38.7, 'alerts': 3},
    {'name': 'Parque Industrial', 'water': 98.6, 'sewage': 92.0, 'losses': 21.3, 'alerts': 0},
    {'name': 'Alto da Serra', 'water': 94.0, 'sewage': 71.8, 'losses': 29.9, 'alerts': 2},
    {'name': 'Ribeirão', 'water': 89.7, 'sewage': 58.4, 'losses': 42.1, 'alerts': 4},
]


def indice(b):
    return round(b["water"] * 0.4 + b["sewage"] * 0.4 + (100 - b["losses"]) * 0.2, 2)


def status(idx):
    return "good" if idx >= 80 else ("watch" if idx >= 65 else "critical")


def alertas(b):
    out = []
    if b["water"] < 95:
        out.append("water coverage below 95%")
    if b["sewage"] < 80:
        out.append("sewage coverage below 80%")
    if b["losses"] > 35:
        out.append("distribution losses above 35%")
    return out


def validar(bairros):
    if not isinstance(bairros, list) or not bairros:
        raise ValueError("expected a non-empty JSON array of neighborhoods")
    for b in bairros:
        for campo in ("name", "water", "sewage", "losses"):
            if campo not in b:
                raise ValueError("missing field: " + campo)
        for campo in ("water", "sewage", "losses"):
            if not 0 <= float(b[campo]) <= 100:
                raise ValueError("%s out of 0-100 in %s" % (campo, b["name"]))
    return bairros


def relatorio(bairros):
    validar(bairros)
    itens = []
    for b in bairros:
        idx = indice(b)
        itens.append({**b, "index": idx, "status": status(idx), "alerts": alertas(b)})
    media = lambda campo: round(sum(float(b[campo]) for b in bairros) / len(bairros), 2)
    return {
        "agent": "ara1090",
        "reference_date": "2026-12-17",
        "neighborhoods": itens,
        "summary": {
            "neighborhoods": len(bairros),
            "water_avg": media("water"),
            "sewage_avg": media("sewage"),
            "losses_avg": media("losses"),
            "alerts": sum(len(i["alerts"]) for i in itens),
        },
    }


def demo():
    return relatorio([dict(b) for b in DEMO_BAIRROS])


def grafico_svg():
    rel = demo()
    linhas = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 460" font-family="sans-serif">',
        '<rect width="900" height="460" fill="#070b16"/>',
        '<text x="40" y="48" font-size="24" font-weight="bold" fill="#eef2ff">ARA 1090 · Sanitation Monitor</text>',
        '<text x="40" y="76" font-size="14" fill="#9aa7c7">Composite index (0-100) by neighborhood — demo data</text>',
    ]
    for i, b in enumerate(rel["neighborhoods"]):
        y = 110 + i * 54
        cor = "#3ddc84" if b["index"] >= 80 else ("#ffb35c" if b["index"] >= 65 else "#ff6b6b")
        linhas.append('<text x="40" y="%d" font-size="15" fill="#eef2ff">%s</text>' % (y + 16, b["name"]))
        linhas.append('<rect x="250" y="%d" width="520" height="22" rx="11" fill="#ffffff" opacity="0.08"/>' % y)
        linhas.append('<rect x="250" y="%d" width="%.1f" height="22" rx="11" fill="%s"/>' % (y, 520 * b["index"] / 100, cor))
        linhas.append('<text x="786" y="%d" font-size="15" font-weight="bold" fill="%s">%.0f</text>' % (y + 16, cor, b["index"]))
    linhas.append("</svg>")
    return "\n".join(linhas) + "\n"
