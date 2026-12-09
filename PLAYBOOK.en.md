# Set Up One Standard for AI

You’ll use one written rule to generate a notice in Claude, Codex, and through a bot, with the same check before delivery.

```mermaid
flowchart LR
  P["Rule and request data"] --> C["Claude"]
  P --> X["Codex"]
  P --> B["Bot selects an engine"]
  C --> V["Same check"]
  X --> V
  B --> V
  V --> R["Reviewed notice or explanation of the error"]
```

## Before you start

Install Python 3.10 or later. For the steps that use the engines, make sure you’re signed in to the Claude Code and Codex CLIs. This kit is free, and the local check runs offline. CLI usage counts toward your account’s usage. The local procedure was verified on Linux on December 9, 2026.

## Kit files

```text
kit/PADRAO.md       Rule for writing the notice
kit/AVISOS.md       Progress messages in the terminal and the bot
kit/caso.json       Sample data for the notice
kit/exemplo.txt     Reference output
kit/aviso.py        Inputs, generation, and validation
modelos/CLAUDE.md   Initial instructions for Claude Code
modelos/AGENTS.md   Initial instructions for Codex
tests/test_aviso.py Automated tests
```

## 1. Open a folder for the test

🧠 You.

```bash
git clone https://github.com/inematds/ia-mesmo-padrao.git
cd ia-mesmo-padrao
python3 -m unittest discover -s tests -v
```

Look for `Ran 6 tests` and `OK`. The test uses a reference response, so it runs without either CLI.

## 2. Write the rule on one page

🧠 You.

Open [PADRAO.md](kit/PADRAO.md). The notice must include the service, maintenance window, impact, and next step. Copy the maintenance window verbatim so the reader gets the correct schedule. The wording of the impact statement can vary. In Nei’s project, the same principle applies to larger tasks, such as producing a guide or publishing a project.

```bash
python3 kit/aviso.py conferir kit/caso.json kit/exemplo.txt
```

Check all four lines. If the result shows `Falhou`, check the prefixes, service, maintenance window, and follow-up channel.

## 3. Point both terminals to the same rule

🤖 Claude Code or Codex, with your approval.

> Open kit/PADRAO.md and kit/AVISOS.md. Read modelos/CLAUDE.md and modelos/AGENTS.md. Show me how each tool will find the rule in my project. Preserve my current instructions. Once I approve, add the reference to the shared rule and run the sample case.

For a new project without instruction files, copy both templates. If the project already has instructions, add the reference and validation step to the files it already uses.

Run the commands below from the root of the clone to try both entry points. In another project, also copy the `kit/` folder into the project root or update both references to your rule. Restart the interactive sessions and ask them to show the four fields before writing a notice.

```bash
cp -n modelos/CLAUDE.md CLAUDE.md
cp -n modelos/AGENTS.md AGENTS.md
python3 kit/aviso.py claude kit/caso.json
python3 kit/aviso.py codex kit/caso.json
```

Both commands should return the same service, maintenance window, and follow-up channel. In the demo, the program explicitly passes the rule to both engines. The templates show how to provide the equivalent instruction in interactive sessions.

## 4. Connect your existing bot

⚙️ Your bot forwards the request once it has all four pieces of information. Test the bot’s input before connecting the messaging app.

```bash
python3 kit/aviso.py bot kit/caso.json --motor claude
python3 kit/aviso.py bot kit/caso.json --motor codex
```

Check that both results use the same format. Whenever your bot receives a request of the type you selected, convert the four fields into an object, call `processar` from the `kit.aviso` module, and pass it a function that calls the configured engine. Use the returned text as the reply to the user. If an error occurs, explain that the notice needs review. Your bot still manages the messaging app, its configuration, and who can request tasks.

To import from your bot, add the root of this clone to the service’s `PYTHONPATH`.

```python
from kit.aviso import executar, processar

def gerar_aviso(dados):
    return processar(dados, lambda pedido: executar("claude", pedido))
```

Choose the engine in the service configuration. Keep the publishing decision outside the generation function. For tasks that produce files, check those files before allowing the publishing workflow to proceed.

## 5. Standardize status messages and keep them separate from delivery

🧠 You define when the task is complete. ⚙️ The bot reports the status it observes.

Read [AVISOS.md](kit/AVISOS.md). Reference this rule in the interactive instructions for both terminals and in your bot’s messaging layer. Verify the behavior by submitting one valid case and another with missing fields. The first returns the notice. The second explains the failure. Use “Terminei” only after the result passes validation.

The `kit/AVISOS.md` file guides the messaging layer. On success the demo prints only the notice. Run `python3 kit/aviso.py conferir kit/caso-incompleto.json kit/exemplo.txt`. The output should start with `Falhou: o pedido precisa dos quatro campos` and exit with code 1.

## Scheduling and monitoring

The demo runs on demand and exits after returning the result. If your bot uses a queue, log the request ID, rule version, engine, status, and reason for any failure. When the rule version changes, start new sessions or reload the context, then run the same case through all three entry points. If you need to keep a separate copy, generate it from the source and compare the result before putting the new version into production.

## Troubleshooting

- The maintenance time changed. Validation rejects the result and explains why. Use the original request to correct the result.
- The program couldn’t find the CLI or its session. Run the CLI command in your terminal and check which account it will use.
- The summary misstated the impact. Compare it with the original request. Add checks for the specific facts your case requires.
- The bot took a different path. Check that it calls the same validation function before sending the reply.

## What to adapt next

Choose a report, a customer service reply, or a publication. Define which fields must match, keep a known test input, and have all three tools deliver the result for that task before expanding the workflow.