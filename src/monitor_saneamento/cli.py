"""CLI: demo | monitor <bairros.json> | grafico [file] | serve | --version [--lang en|pt|es]"""
import json
import sys

from . import __version__
from .core import demo, grafico_svg, relatorio
from .server import serve

TITULOS = {"en": "Sanitation Monitor", "pt": "Monitor de Saneamento",
           "es": "Monitor de Saneamiento"}


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang, pos, i = "en", [], 0
    while i < len(args):
        if args[i] == "--lang" and i + 1 < len(args):
            lang = args[i + 1]
            i += 2
        else:
            pos.append(args[i])
            i += 1
    cmd = pos[0] if pos else ""
    try:
        if cmd in ("--version", "version"):
            print("ara1090 " + __version__)
        elif cmd == "demo":
            print("ARA 1090 · " + TITULOS.get(lang, TITULOS["en"]), file=sys.stderr)
            print(json.dumps(demo(), ensure_ascii=False))
        elif cmd == "monitor":
            if len(pos) < 2:
                raise ValueError("usage: ara1090 monitor <bairros.json>")
            with open(pos[1], encoding="utf-8") as f:
                print(json.dumps(relatorio(json.load(f)), ensure_ascii=False))
        elif cmd == "grafico":
            destino = pos[1] if len(pos) > 1 else "assets/grafico.svg"
            with open(destino, "w", encoding="utf-8", newline="\n") as f:
                f.write(grafico_svg())
            print("grafico: " + destino)
        elif cmd == "serve":
            serve()
        else:
            print("ARA 1090 · %s %s\nusage: ara1090 <demo|monitor <file>|grafico [file]|serve|--version> [--lang en|pt|es]"
                  % (TITULOS.get(lang, TITULOS["en"]), __version__))
    except Exception as e:
        print("error:", e, file=sys.stderr)
        return 1
    return 0
