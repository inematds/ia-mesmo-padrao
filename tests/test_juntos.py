"""Trava de push, gancho comum e conferidor de drift: as três peças que juntam Claude, Codex e bot."""
import io
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from kit import auditar, drift, gancho

RAIZ = Path(__file__).resolve().parents[1]
TRAVA = RAIZ / "kit/trava"


def git(*a, cwd, env=None):
    return subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True, env=env)


class TravaTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        git("init", "-q", "--bare", "remoto.git", cwd=self.tmp)
        self.repo = self.tmp / "repo"
        git("init", "-q", "-b", "main", "repo", cwd=self.tmp)
        (self.repo / "a.txt").write_text("x")
        git("add", "a.txt", cwd=self.repo)
        git("-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", "a", cwd=self.repo)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def push(self, confere, extra_env=None):
        (self.repo / ".padrao-confere").write_text(confere + "\n")
        env = {**os.environ, **(extra_env or {})}
        return git("-c", f"core.hooksPath={TRAVA}", "push", "-q", "../remoto.git", "main", cwd=self.repo, env=env)

    def test_conferencia_reprovada_barra(self):
        r = self.push("echo 'janela diferente do pedido'; exit 1")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("janela diferente do pedido", r.stderr)

    def test_conferencia_aprovada_passa(self):
        self.assertEqual(self.push("true").returncode, 0)

    def test_liberacao_consciente_fica_no_log(self):
        self.assertEqual(self.push("exit 1", {"PADRAO_LIBERA": "teste"}).returncode, 0)
        self.assertIn("LIBERADO", (self.repo / ".git/padrao-trava.log").read_text())

    def test_log_registra_agente_versao_e_motivo(self):
        self.push("echo 'faltou a janela'; exit 1", {"PADRAO_AGENTE": "gemini"})
        linha = (self.repo / ".git/padrao-trava.log").read_text().strip().splitlines()[-1]
        self.assertIn("BARRADO agente=gemini padrao=", linha)
        self.assertIn("commit=", linha)
        self.assertIn('motivo="faltou a janela"', linha)

    def test_servidor_roda_a_mesma_conferencia(self):
        modelo = (RAIZ / "modelos/github-padrao.yml").read_text()
        self.assertIn(".padrao-confere", modelo)
        self.assertEqual(modelo, (RAIZ / ".github/workflows/padrao.yml").read_text())

    def test_hook_local_continua_rodando(self):
        local = self.repo / ".git/hooks/pre-push"
        local.write_text(f"#!/bin/sh\necho rodou > {self.tmp}/local.txt\n")
        local.chmod(0o755)
        self.push("true")
        self.assertTrue((self.tmp / "local.txt").exists())


class GanchoTest(unittest.TestCase):
    def roda(self, evento):
        return gancho.main(io.StringIO(json.dumps(evento)))

    def test_claude_e_codex_barrados_pela_mesma_trava(self):
        claude = {"tool_name": "Bash", "tool_input": {"command": "git push --no-verify"}}
        codex = {"tool_name": "shell", "tool_input": {"command": ["bash", "-lc", "git push --no-verify"]}}
        self.assertEqual(self.roda(claude), 2)
        self.assertEqual(self.roda(codex), 2)

    def test_comando_comum_passa_e_citacao_nao_e_execucao(self):
        self.assertEqual(self.roda({"tool_name": "Bash", "tool_input": {"command": "git push"}}), 0)
        self.assertEqual(self.roda({"tool_name": "Bash", "tool_input": {"command": "echo 'git push --no-verify'"}}), 0)

    def test_entrada_estranha_nunca_trava(self):
        self.assertEqual(gancho.main(io.StringIO("não é json")), 0)


class DriftTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        git("init", "-q", str(self.tmp), cwd=self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def monta(self):
        regra = "Leia kit/PADRAO.md e responda como kit/AVISOS.md.\n"
        (self.tmp / "CLAUDE.md").write_text(regra)
        (self.tmp / "AGENTS.md").write_text(regra)
        for d, f in ((".claude", "settings.json"), (".codex", "hooks.json")):
            (self.tmp / d).mkdir()
            (self.tmp / d / f).write_text('{"command": "python3 kit/gancho.py"}')
        (self.tmp / ".padrao-confere").write_text("true\n")
        git("config", "core.hooksPath", "kit/trava", cwd=self.tmp)

    def test_tudo_no_lugar(self):
        self.monta()
        bot = self.tmp / "bot.txt"
        bot.write_text("kit/PADRAO.md kit/AVISOS.md")
        self.assertEqual(drift.conferir(self.tmp, bot), [])

    def test_acusa_a_peca_que_ficou_para_tras(self):
        self.monta()
        (self.tmp / ".codex/hooks.json").write_text("{}")
        (self.tmp / "AGENTS.md").write_text("Leia kit/PADRAO.md.\n")
        falta = drift.conferir(self.tmp)
        self.assertIn("Codex sem o gancho comum (.codex/hooks.json → kit/gancho.py)", falta)
        self.assertIn("AGENTS.md não aponta a regra de retorno kit/AVISOS.md", falta)


class AuditarTest(DriftTest):
    def log(self, *linhas):
        (self.tmp / ".git/padrao-trava.log").write_text("".join(l + "\n" for l in linhas))

    def test_projeto_em_ordem_passa(self):
        self.monta()
        self.log("2026-12-10 10:00:00 ok agente=codex padrao=x commit=a")
        falta, aviso, info = auditar.auditar(self.tmp, conferir=False)
        self.assertEqual(falta, [])
        self.assertIn("quem enviou: codex 1", info)

    def test_acusa_furo_regra_velha_e_servidor_ausente(self):
        self.monta()
        (self.tmp / "kit").mkdir()
        (self.tmp / "kit/PADRAO.md").write_text("regra nova")
        self.log("2026-12-10 10:00:00 ok agente=claude padrao=velha123456 commit=a",
                 '2026-12-10 11:00:00 LIBERADO agente=humano padrao=velha123456 commit=b motivo="pressa"')
        falta, aviso, _ = auditar.auditar(self.tmp, conferir=False)
        texto = "\n".join(aviso)
        self.assertIn("versão antiga da regra", texto)
        self.assertIn('motivo="pressa"', texto)
        self.assertIn("sem conferência no servidor", texto)

    def test_conferencia_reprovada_e_falta(self):
        self.monta()
        (self.tmp / ".padrao-confere").write_text("echo 'janela errada'; exit 1\n")
        falta, _, _ = auditar.auditar(self.tmp)
        self.assertIn("conferência reprova agora: janela errada", falta)


if __name__ == "__main__":
    unittest.main()
