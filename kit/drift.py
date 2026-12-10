#!/usr/bin/env python3
"""Confere se Claude, Codex e bot ainda apontam para as mesmas peças. Só lê.

Texto igual não basta: o padrão também precisa da mesma trava (push), do mesmo gancho (comandos) e da mesma regra de
retorno (avisos). Este conferidor olha as quatro camadas num projeto e sai 1 se alguma ficou para trás.

Uso: python3 kit/drift.py [pasta-do-projeto] [--bot caminho/do/prompt-do-bot]
"""
import json
import subprocess
import sys
from pathlib import Path


def conferir(raiz, prompt_bot=None):
    raiz = Path(raiz)
    falta = []

    def le(p):
        try:
            return (raiz / p).read_text(encoding="utf-8")
        except OSError:
            return ""

    claude, agents = le("CLAUDE.md"), le("AGENTS.md")
    for nome, txt in (("CLAUDE.md", claude), ("AGENTS.md", agents)):
        if "kit/PADRAO.md" not in txt:
            falta.append(f"{nome} não aponta a regra kit/PADRAO.md")
        if "kit/AVISOS.md" not in txt:
            falta.append(f"{nome} não aponta a regra de retorno kit/AVISOS.md")
    if "kit/gancho.py" not in le(".claude/settings.json"):
        falta.append("Claude sem o gancho comum (.claude/settings.json → kit/gancho.py)")
    if "kit/gancho.py" not in le(".codex/hooks.json"):
        falta.append("Codex sem o gancho comum (.codex/hooks.json → kit/gancho.py)")
    try:
        hp = subprocess.run(["git", "-C", str(raiz), "config", "--get", "core.hooksPath"],
                            capture_output=True, text=True, timeout=10).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        hp = ""
    if hp.rstrip("/") != "kit/trava":
        falta.append("trava de push desligada (git config core.hooksPath kit/trava)")
    if not le(".padrao-confere").strip():
        falta.append("sem .padrao-confere (o comando que a trava roda)")
    if prompt_bot is not None:
        try:
            bot = Path(prompt_bot).read_text(encoding="utf-8")
        except OSError:
            bot = ""
        for peca in ("kit/PADRAO.md", "kit/AVISOS.md"):
            if peca not in bot:
                falta.append(f"bot não aponta {peca}")
    return falta


def main(a):
    raiz = next((x for x in a if not x.startswith("--") and (not a.index(x) or a[a.index(x) - 1] != "--bot")), ".")
    bot = a[a.index("--bot") + 1] if "--bot" in a else None
    falta = conferir(raiz, bot)
    for f in falta:
        print(f"[falta] {f}")
    if not bot and not falta: print("[aviso] bot não conferido: passe --bot <prompt-do-bot>")
    print("Terminei: as entradas conferidas usam as mesmas peças." if not falta else f"Falhou: {len(falta)} peça(s) fora do lugar.")
    return 1 if falta else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
