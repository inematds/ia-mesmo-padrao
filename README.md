# IA no Mesmo Padrão

[![IA no Mesmo Padrão](guia/assets/banner.jpg)](https://inematds.github.io/ia-mesmo-padrao/guia/)

Português · [English](README.en.md) · [Español](README.es.md)

## O que é

Você quer pedir a mesma tarefa no Claude, no Codex e no bot sem ensinar seu jeito de trabalhar três vezes. Este kit mostra como guardar um padrão em um lugar, usá-lo nos três caminhos e revisar a entrega pela mesma lista. O exercício cria um aviso de manutenção. Você pode conferir um exemplo localmente ou usar as CLIs autenticadas para gerar seus próprios avisos.

[Leia o guia](https://inematds.github.io/ia-mesmo-padrao/guia/) · [Construa do zero](PLAYBOOK.md)

### Como o Nei fez no INEMA

Em 9 de dezembro de 2026, o INEMA colocou a regra comum no arquivo global do Claude. O Codex recebeu uma cópia derivada, com uma rotina que a atualiza ao mudar a fonte e verifica divergências. O bot v3 passou a orientar tanto Claude quanto Codex a ler a regra e usar a habilidade indicada para cada tarefa. A atualização do bot ficou na versão 3.51.30, commit `0f75da1`. Os dois terminais carregam também uma instrução de avisos de andamento. No bot, os rótulos chegam em texto simples.

O kit reproduz o método em uma escala pequena. Cada entrada usa o texto de `kit/PADRAO.md` e chama a mesma conferência. Mesmo padrão significa preservar os fatos e a estrutura combinada. A redação continua a cargo de cada modelo.

### Pedido para copiar

> Leia este README e o PLAYBOOK.md. Explique como o mesmo padrão chega ao Claude, ao Codex e ao bot. Mostre o aviso de exemplo e o que a checagem consegue medir. Espere meu sim antes de instalar ou editar algo. Com meu sim, rode os testes e mostre onde eu poderia aplicar o método em uma tarefa recorrente minha.

## Instalação técnica

Requer Python 3.10 ou mais recente. A verificação local usa a biblioteca padrão, sem dependências externas. Para gerar com IA, instale e autentique as CLIs `claude` e `codex` em suas respectivas contas. O kit é gratuito. O uso das CLIs depende da sua conta. Nenhum serviço de mensagens é necessário no exercício.

```bash
git clone https://github.com/inematds/ia-mesmo-padrao.git
cd ia-mesmo-padrao
python3 -m unittest discover -s tests -v
python3 kit/aviso.py conferir kit/caso.json kit/exemplo.txt
```

O modo de bot usa a mesma execução chamada por um recebimento local. Para conectar o seu bot já existente, veja o [passo 4 do playbook](PLAYBOOK.md#4-ligue-o-bot-existente).

## O processo, do início ao fim

1. 🧠 Você escolhe uma tarefa recorrente e registra as regras em `kit/PADRAO.md`. Para tirar dúvida sobre a tarefa do exercício, abra `kit/caso.json`.
2. 🤖 O Claude gera e o programa confere. Rode `python3 kit/aviso.py claude kit/caso.json`.
3. 🤖 O Codex gera e o programa confere. Rode `python3 kit/aviso.py codex kit/caso.json`.
4. ⚙️ A entrada do bot usa a mesma regra com o motor indicado. Rode `python3 kit/aviso.py bot kit/caso.json --motor claude`. Troque por `--motor codex` para provar a outra rota.
5. 🧠 Você lê o impacto e confere se ele é fiel ao pedido. A checagem local valida a estrutura, o serviço, a janela e o canal de acompanhamento. A fidelidade do resumo ainda merece revisão humana.
6. ⚙️ Ao alterar o padrão, rode `python3 -m unittest discover -s tests -v` e repita o mesmo caso nas três entradas. Os avisos de estado seguem [a regra compartilhada](kit/AVISOS.md).

## Evidência

Os seis testes cobrem a regra compartilhada nas três entradas, formato, dados alterados, entrada inválida, variação de redação e bloqueio da saída reprovada. O guia é a trilha de aprendizado, o playbook ensina a adaptação e o repositório contém o kit funcional.
