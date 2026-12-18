"""CLI: demo | plan <file.json> | grafico [out.svg] | serve | --version."""
import json
import sys

from . import __version__
from .core import demo_result, grafico_svg, plan_routine
from .server import PORTA_PADRAO, serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print(f"ara1718 {__version__}")
        elif cmd == "demo":
            print(json.dumps(demo_result(), indent=2, ensure_ascii=False))
        elif cmd == "plan":
            if len(args) < 2:
                raise ValueError("usage: ara1718 plan <file.json>")
            with open(args[1], encoding="utf-8") as fh:
                print(json.dumps(plan_routine(json.load(fh)), indent=2, ensure_ascii=False))
        elif cmd == "grafico":
            svg = grafico_svg()
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as fh:
                    fh.write(svg)
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            serve(int(args[1]) if len(args) > 1 else PORTA_PADRAO)
        else:
            print("usage: ara1718 demo | plan <file.json> | grafico | serve | --version",
                  file=sys.stderr)
            return 2
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0
