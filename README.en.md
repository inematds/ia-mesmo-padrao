# One Standard for AI

[![One Standard for AI](guia/assets/banner-en.jpg)](https://inematds.github.io/ia-mesmo-padrao/guia/en/)

Português · [English](README.en.md) · [Español](README.es.md)

## What it is

You want to give Claude, Codex, and the bot the same task without teaching them how you work three times. This kit shows you how to keep a standard in one place, use it across all three entry points, and review the results against the same checklist. The exercise creates a maintenance notice. You can check an example locally or use the authenticated CLIs to generate your own notices.

[Read the guide](https://inematds.github.io/ia-mesmo-padrao/guia/en/) · [Build from scratch](PLAYBOOK.en.md)

### How Nei did it at INEMA

On December 9, 2026, INEMA put the shared rule in Claude’s global instructions file. Codex received a copy derived from that file, with a routine that updates the copy when the source changes and checks for discrepancies. The v3 bot began instructing both Claude and Codex to read the rule and use the designated skill for each task. The bot update shipped in version 3.51.30, commit `0f75da1`. Both terminal tools also load an instruction for progress updates. In the bot, the labels appear as plain text.

The kit reproduces the method on a small scale. Each entry point uses the text in `kit/PADRAO.md` and runs the same check. Following the same standard means preserving the facts and the agreed structure. Each model chooses its own wording.

### Prompt to copy

> Read this README and PLAYBOOK.md. Explain how Claude, Codex, and the bot all get the same standard. Show me the example notice and what the check can measure. Wait for my approval before installing or editing anything. Once I approve, run the tests and show me where I could apply the method to one of my recurring tasks.

## Technical setup

Requires Python 3.10 or later. The local check uses the standard library and has no external dependencies. To generate notices with AI, install the `claude` and `codex` CLIs and sign in to their respective accounts. The kit is free. Access to the CLIs depends on your account. The exercise requires no messaging service.

```bash
git clone https://github.com/inematds/ia-mesmo-padrao.git
cd ia-mesmo-padrao
python3 -m unittest discover -s tests -v
python3 kit/aviso.py conferir kit/caso.json kit/exemplo.txt
```

Bot mode runs the same workflow when it receives a request locally. To connect your existing bot, see [step 4 of the playbook](PLAYBOOK.en.md#4-connect-your-existing-bot).

## The process from start to finish

1. 🧠 Choose a recurring task and record its rules in `kit/PADRAO.md`. For details about the task used in the exercise, open `kit/caso.json`.
2. 🤖 Claude generates the notice, and the program checks it. Run `python3 kit/aviso.py claude kit/caso.json`.
3. 🤖 Codex generates the notice, and the program checks it. Run `python3 kit/aviso.py codex kit/caso.json`.
4. ⚙️ The bot entry point applies the same rule with the specified engine. Run `python3 kit/aviso.py bot kit/caso.json --motor claude`. Switch to `--motor codex` to test the other route.
5. 🧠 Read the impact summary and check that it accurately reflects the request. The local check validates the structure, the service, the maintenance window, and the channel for updates. Review the summary yourself to confirm that it accurately reflects the request.
6. ⚙️ When you change the standard, run `python3 -m unittest discover -s tests -v` and rerun the same case through all three entry points. Status updates follow [the shared rule](kit/AVISOS.md).

## Evidence

The six tests cover the shared rule across all three entry points, formatting, altered data, invalid input, variations in wording, and rejection of output that fails the check. The guide walks you through the method, the playbook shows you how to adapt it, and the repository contains the working kit.