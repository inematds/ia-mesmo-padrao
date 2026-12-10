#!/usr/bin/env python3
"""Gancho comum: a mesma trava de comando no Claude Code e no Codex.

Os dois terminais chamam este arquivo antes de rodar um comando de shell (evento PreToolUse) e mandam um JSON com
{"tool_name", "tool_input": {"command"}}. O Codex pode mandar o comando como lista ou com outro nome de ferramenta:
o gancho normaliza. Cada trava é uma linha em kit/travas.json: {"id", "padrao" (regex), "exceto" (opcional),
"mensagem"}. Comando que casa → sai 2 e a mensagem volta para a IA, que corrige e tenta de novo.
Erro do próprio gancho nunca trava a sessão (sai 0).

Ligar: modelos/claude-settings.json (Claude) e modelos/codex-hooks.json (Codex). O Codex pede para você
aprovar o gancho novo uma vez no terminal (/hooks).
"""
import json
import re
import sys
from pathlib import Path

TRAVAS = Path(__file__).resolve().parent / "travas.json"


def normaliza(evento):
    ti = evento.get("tool_input") or {}
    cmd = ti.get("command") if isinstance(ti, dict) else None
    if isinstance(cmd, list):
        cmd = cmd[-1] if cmd else ""
    return cmd or ""


def checar(comando, travas):
    # citação não é execução: tira o texto entre aspas antes de comparar
    alvo = re.sub(r"'[^']*'|\"(?:[^\"\\]|\\.)*\"", "''", comando)
    for t in travas:
        if re.search(t["padrao"], alvo) and not (t.get("exceto") and re.search(t["exceto"], alvo)):
            return t
    return None


def main(fonte=sys.stdin, travas_path=TRAVAS):
    try:
        evento = json.load(fonte)
        travas = json.loads(Path(travas_path).read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return 0
    t = checar(normaliza(evento), travas)
    if t:
        print(f"[trava {t['id']}] {t['mensagem']}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
