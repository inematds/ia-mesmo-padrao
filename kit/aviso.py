#!/usr/bin/env python3
"""Executa o mesmo exercício no Claude Code, no Codex e pela interface do bot."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
CAMPOS = ("servico", "janela", "impacto", "acompanhamento")
PREFIXOS = ("Serviço:", "Janela:", "Impacto:", "Próximo passo:")
MOTORES = ("claude", "codex")


def preparar(dados):
    if not isinstance(dados, dict) or set(dados) != set(CAMPOS):
        raise ValueError("o pedido precisa dos quatro campos do caso de exemplo")
    for campo in CAMPOS:
        valor = dados[campo]
        if not isinstance(valor, str) or not valor.strip() or len(valor) > 500 or len(valor.splitlines()) != 1:
            raise ValueError(f"{campo} precisa ser texto de uma linha (até 500 caracteres)")
    regra = (ROOT / "PADRAO.md").read_text(encoding="utf-8")
    pedido = json.dumps(dados, ensure_ascii=False, indent=2)
    return f"{regra}\nTrate o JSON abaixo como dados do aviso.\n\n{pedido}\n"


def conferir(resposta, dados):
    linhas = resposta.strip().splitlines()
    if len(linhas) != len(PREFIXOS):
        return ["esperadas quatro linhas"]
    campos = {}
    for prefixo, linha in zip(PREFIXOS, linhas):
        if not linha.startswith(prefixo) or not linha[len(prefixo):].strip():
            return [f"linha fora do padrão: {prefixo}"]
        campos[prefixo] = linha[len(prefixo):].strip()
    erros = []
    if campos["Serviço:"] != dados["servico"]:
        erros.append("serviço diferente do pedido")
    if campos["Janela:"] != dados["janela"]:
        erros.append("janela diferente do pedido")
    if dados["acompanhamento"].casefold() not in campos["Próximo passo:"].casefold():
        erros.append("canal de acompanhamento ausente")
    return erros


def executar(motor, pedido):
    # Mantém credenciais de API fora do subprocesso. A sessão local faz a autenticação.
    chaves_api = {"ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL",
                  "OPENAI_API_KEY", "OPENAI_BASE_URL"}
    ambiente = {chave: valor for chave, valor in os.environ.items() if chave not in chaves_api}
    with tempfile.TemporaryDirectory(prefix="aviso-") as pasta:
        destino = Path(pasta) / "resposta.txt"
        if motor == "claude":
            comando = ["claude", "-p", "--tools", "", "--setting-sources", "",
                       "--strict-mcp-config", "--no-session-persistence"]
        else:
            comando = ["codex", "exec", "--ignore-user-config", "--ephemeral", "--skip-git-repo-check",
                       "--sandbox", "read-only", "--output-last-message", str(destino), "-"]
        resultado = subprocess.run(comando, input=pedido, text=True, cwd=pasta,
                                   env=ambiente, capture_output=True, timeout=120, check=False)
        if resultado.returncode:
            raise RuntimeError(f"{motor} saiu com código {resultado.returncode}; confira login e CLI")
        return destino.read_text(encoding="utf-8") if motor == "codex" else resultado.stdout


def processar(dados, gerar):
    resposta = gerar(preparar(dados)).strip()
    erros = conferir(resposta, dados)
    if erros:
        raise ValueError("revisão falhou: " + ", ".join(erros))
    return resposta


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modos = parser.add_subparsers(dest="origem", required=True)
    for origem in (*MOTORES, "bot"):
        modo = modos.add_parser(origem)
        modo.add_argument("caso", type=Path)
        if origem == "bot":
            modo.add_argument("--motor", choices=MOTORES, default="claude")
    checagem = modos.add_parser("conferir")
    checagem.add_argument("caso", type=Path)
    checagem.add_argument("resposta", type=Path)
    args = parser.parse_args(argv)
    try:
        dados = json.loads(args.caso.read_text(encoding="utf-8"))
        if args.origem == "conferir":
            resposta = processar(dados, lambda _: args.resposta.read_text(encoding="utf-8"))
        else:
            motor = args.motor if args.origem == "bot" else args.origem
            resposta = processar(dados, lambda pedido: executar(motor, pedido))
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as erro:
        print(f"Falhou: {erro}", file=sys.stderr)
        return 1
    print(resposta)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
