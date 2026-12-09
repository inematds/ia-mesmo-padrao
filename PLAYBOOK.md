# Monte sua IA no Mesmo Padrão

Você vai usar uma regra escrita para gerar um aviso no Claude, no Codex e na entrada de um bot, com uma só conferência antes de entregar.

```mermaid
flowchart LR
  P["Regra e dados do pedido"] --> C["Claude"]
  P --> X["Codex"]
  P --> B["Bot escolhe um dos motores"]
  C --> V["Mesma conferência"]
  X --> V
  B --> V
  V --> R["Aviso revisado ou erro explicado"]
```

## Antes de começar

Instale Python 3.10 ou mais recente. Para a etapa com os motores, use as CLIs do Claude Code e do Codex já autenticadas. Este kit é gratuito e a conferência local não depende de rede. O consumo das CLIs segue a sua conta. A receita local foi verificada em Linux em 09/12/2026.

## Arquivos do kit

```text
kit/PADRAO.md       Regra de autoria do aviso
kit/AVISOS.md       Respostas de andamento no terminal e no bot
kit/caso.json       Dados fictícios do aviso
kit/exemplo.txt     Saída de referência
kit/aviso.py        Entradas, geração e conferência
modelos/CLAUDE.md   Instrução inicial do Claude Code
modelos/AGENTS.md   Instrução inicial do Codex
tests/test_aviso.py Testes automatizados
```

## 1. Abra uma pasta para a prova

🧠 Você.

```bash
git clone https://github.com/inematds/ia-mesmo-padrao.git
cd ia-mesmo-padrao
python3 -m unittest discover -s tests -v
```

Confira `Ran 6 tests` e `OK`. O teste usa uma resposta de referência, por isso funciona com as CLIs desligadas.

## 2. Escreva a regra em uma página

🧠 Você.

Abra [PADRAO.md](kit/PADRAO.md). O aviso pede serviço, janela, impacto e próximo passo. A janela é copiada literalmente para que o leitor receba o horário de manutenção correto. A frase de impacto pode variar. No projeto do Nei, o mesmo princípio vale para tarefas maiores, como produzir um guia ou publicar um projeto.

```bash
python3 kit/aviso.py conferir kit/caso.json kit/exemplo.txt
```

Confira as quatro linhas. Se o resultado mostrar `Falhou`, verifique os prefixos, serviço, janela e canal de acompanhamento.

## 3. Aponte os dois terminais para a mesma regra

🤖 Claude Code ou Codex, com sua aprovação.

> Abra kit/PADRAO.md e kit/AVISOS.md. Leia modelos/CLAUDE.md e modelos/AGENTS.md. Mostre como cada ferramenta vai encontrar a regra no meu projeto. Preserve minhas instruções atuais. Só depois do meu sim, inclua a referência à regra compartilhada e rode o caso de exemplo.

Em um projeto novo sem arquivos de instrução, copie os dois modelos. Em um projeto com instruções existentes, incorpore a referência e o passo de checagem aos arquivos já usados.

Rode os comandos abaixo na raiz do clone para experimentar as duas entradas. Em outro projeto, copie também a pasta `kit/` para a raiz ou adapte a referência dos dois modelos ao local da sua regra. Reinicie as sessões interativas e peça que mostrem os quatro campos antes de criar o aviso.

```bash
cp -n modelos/CLAUDE.md CLAUDE.md
cp -n modelos/AGENTS.md AGENTS.md
python3 kit/aviso.py claude kit/caso.json
python3 kit/aviso.py codex kit/caso.json
```

Os dois comandos devem devolver o mesmo serviço, janela e canal de acompanhamento. Na execução demonstrativa, o programa envia a regra aos dois motores explicitamente. Os modelos de arquivos mostram como dar a instrução equivalente nas sessões interativas.

## 4. Ligue o bot existente

⚙️ O seu bot encaminha o pedido depois de receber os quatro dados. Veja a entrada funcionando antes de ligar o aplicativo de mensagens.

```bash
python3 kit/aviso.py bot kit/caso.json --motor claude
python3 kit/aviso.py bot kit/caso.json --motor codex
```

Confira o mesmo formato. Cada vez que o seu bot receber um pedido do tipo escolhido, converta os quatro campos em um objeto, chame `processar` do módulo `kit.aviso` e passe uma função que chama o motor configurado. Use o texto retornado como resposta ao usuário. Se houver erro, explique que o aviso precisa de revisão. O aplicativo de mensagens, sua configuração e o controle de quem pode pedir tarefas continuam no seu bot.

Para importar no bot, inclua a raiz deste clone no `PYTHONPATH` do serviço.

```python
from kit.aviso import executar, processar

def gerar_aviso(dados):
    return processar(dados, lambda pedido: executar("claude", pedido))
```

Escolha o motor na configuração do serviço. Mantenha a decisão de publicar fora da função de geração. Em tarefas que produzem arquivos, faça a conferência desses arquivos antes de permitir o fluxo de publicação.

## 5. Padronize o retorno sem misturar mensagem e entrega

🧠 Você define quando a tarefa termina. ⚙️ O bot informa o estado observado.

Leia [AVISOS.md](kit/AVISOS.md). Referencie essa regra na instrução interativa dos dois terminais e na camada de mensagens do seu bot. Comprove pedindo um caso válido e outro com campos faltando. O primeiro entrega o aviso. O segundo dá o motivo da falha. A palavra “Terminei” só vale depois de passar pela conferência.

O arquivo `kit/AVISOS.md` orienta a camada de mensagens. O demonstrador entrega o aviso puro em caso de sucesso. Rode `python3 kit/aviso.py conferir kit/caso-incompleto.json kit/exemplo.txt`. O resultado deve começar com `Falhou: o pedido precisa dos quatro campos` e sair com código 1.

## Agendamento e monitoramento

A demonstração roda sob demanda e encerra após o resultado. Se o seu bot usa uma fila, registre o identificador do pedido, a versão da regra, o motor, o estado e o motivo de eventual falha. Em uma troca de versão da regra, abra sessões novas ou recarregue o contexto e repita o mesmo caso nas três entradas. Se você precisar manter uma cópia separada, gere-a a partir da fonte e compare o resultado antes de colocar a versão em produção.

## Quando der errado

- Mudou o horário. A conferência reprova e devolve o motivo. Corrija o resultado a partir do pedido original.
- O programa não achou a CLI ou a sessão. Rode o comando da CLI no seu terminal e confira a conta que será usada.
- O impacto foi mal resumido. Compare com o texto do pedido. Inclua checagens específicas para fatos que o seu caso exige.
- O bot tomou outro caminho. Confira se ele chama a mesma função de revisão antes de mandar a resposta.

## Próxima adaptação

Escolha um relatório, uma resposta de atendimento ou uma publicação. Defina os campos que precisam bater, mantenha uma entrada de teste conhecida e faça as três ferramentas entregarem essa tarefa antes de expandir o fluxo.
