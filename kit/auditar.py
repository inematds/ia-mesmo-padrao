#!/usr/bin/env python3
"""Auditoria de uma vez: responde as cinco perguntas da seção "Como auditar" e dá um relatório só.

Uso: python3 kit/auditar.py [pasta-do-projeto] [--bot <prompt-do-bot>] [--sem-conferir]

1. Alguma peça ficou para trás?         → conferência de drift (kit/drift.py)
2. A conferência passa agora?           → roda o comando de .padrao-confere
3. A trava está ligada? Quem enviou?    → core.hooksPath + .git/padrao-trava.log (por agente)
4. Alguém entregou com a regra velha?   → padrao= do log diferente do hash atual do kit/PADRAO.md
5. Alguém furou a trava?                → LIBERADO e tempo-esgotado no log; conferência no servidor existe?
O conteúdo fiel ao pedido continua com revisão humana: o relatório lembra disso no fim.
Sai 0 sem falta, 1 com falta. Avisos não reprovam.
"""
import hashlib
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drift  # noqa: E402


def git(raiz, *a):
    r = subprocess.run(["git", *a], cwd=raiz, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def hash_regra(raiz):
    alvo = raiz / "kit/PADRAO.md"
    if not alvo.exists():
        alvo = raiz / ".padrao-confere"
    return hashlib.sha256(alvo.read_bytes()).hexdigest()[:12] if alvo.exists() else ""


def ler_log(raiz):
    gitdir = git(raiz, "rev-parse", "--git-common-dir")
    if not gitdir:
        return []
    log = (raiz / gitdir) if not Path(gitdir).is_absolute() else Path(gitdir)
    log = log / "padrao-trava.log"
    if not log.exists():
        return []
    linhas = []
    for l in log.read_text(errors="replace").splitlines():
        campos = dict(re.findall(r'(\w+)=("[^"]*"|\S+)', l))
        partes = l.split()
        res = partes[2] if len(partes) > 2 else "?"
        linhas.append({"linha": l, "resultado": res, **{k: v.strip('"') for k, v in campos.items()}})
    return linhas


def auditar(raiz, bot=None, conferir=True):
    falta, aviso, info = [], [], []
    # 1. drift
    for f in drift.conferir(raiz, bot):
        falta.append(f"peça fora do lugar: {f}")
    if not bot:
        aviso.append("bot não conferido: passe --bot <prompt-do-bot>")
    # 2. conferência agora
    regra = raiz / ".padrao-confere"
    cmd = ""
    if regra.exists():
        cmd = next((l for l in regra.read_text().splitlines() if l.strip() and not l.lstrip().startswith("#")), "")
    if not cmd:
        falta.append("sem comando de conferência em .padrao-confere")
    elif conferir:
        r = subprocess.run(["bash", "-c", cmd], cwd=raiz, capture_output=True, text=True, timeout=300)
        if r.returncode == 0:
            info.append(f"conferência passa agora ({cmd})")
        else:
            ultima = (r.stdout + r.stderr).strip().splitlines()[-1:] or ["sem saída"]
            falta.append(f"conferência reprova agora: {ultima[0][:160]}")
    # 3. trava e quem enviou
    # a trava desligada já sai na conferência de drift (passo 1)
    log = ler_log(raiz)
    if not log:
        aviso.append("log da trava vazio: nenhum push conferido ainda")
    else:
        por = Counter(e.get("agente", "sem-registro") for e in log)
        res = Counter(e["resultado"] for e in log)
        info.append(f"{len(log)} envio(s) no log · " + ", ".join(f"{k} {v}" for k, v in res.items()))
        info.append("quem enviou: " + ", ".join(f"{k} {v}" for k, v in por.items()))
        # 4. regra velha
        atual = hash_regra(raiz)
        velhos = [e for e in log if e.get("padrao") and atual and e["padrao"] != atual and e["resultado"] != "BARRADO"]
        if velhos:
            aviso.append(f"{len(velhos)} envio(s) aceitos com versão antiga da regra (padrao≠{atual}); "
                         f"último: {velhos[-1]['linha'][:120]}")
        # 5. furos
        for e in log:
            if e["resultado"] in ("LIBERADO", "tempo-esgotado"):
                aviso.append(f"trava furada: {e['linha'][:160]}")
    servidor = list((raiz / ".github/workflows").glob("*.yml")) if (raiz / ".github/workflows").is_dir() else []
    if not any(".padrao-confere" in p.read_text(errors="replace") for p in servidor):
        aviso.append("sem conferência no servidor: copie modelos/github-padrao.yml para .github/workflows/padrao.yml")
    return falta, aviso, info


def main(a):
    a = list(a)
    bot = None
    if "--bot" in a:
        i = a.index("--bot")
        bot = Path(a[i + 1])
        del a[i:i + 2]
    soltos = [x for x in a if not x.startswith("--")]
    raiz = Path(soltos[0] if soltos else ".").resolve()
    falta, aviso, info = auditar(raiz, bot, "--sem-conferir" not in a)
    print(f"Auditoria do padrão — {raiz}")
    for i in info:
        print(f"[ok] {i}")
    for w in aviso:
        print(f"[aviso] {w}")
    for f in falta:
        print(f"[falta] {f}")
    print("[humano] a fidelidade do conteúdo ao pedido não é medida aqui: revise uma amostra.")
    print("Terminei: auditoria sem falta." if not falta else f"Falhou: {len(falta)} falta(s).")
    return 1 if falta else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
