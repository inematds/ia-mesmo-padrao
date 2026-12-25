# IA no Mesmo Padrão — Claude, Codex e bot juntos

[![IA no Mesmo Padrão](guia/assets/banner.jpg)](https://inematds.github.io/ia-mesmo-padrao/guia/)

Português · [English](README.en.md) · [Español](README.es.md)

## O que é

Você usa Claude, Codex e um bot no mesmo trabalho e quer que os três entreguem igual. Escrever a regra uma vez é o começo, mas não basta: este kit junta a regra com uma trava no push e um gancho nos comandos, que valem para os três. Uma conferência mostra quando uma das peças ficou para trás. O exercício cria um aviso de manutenção, e você pode testar tudo localmente.

[Leia o guia](https://inematds.github.io/ia-mesmo-padrao/guia/) · [Construa do zero](PLAYBOOK.md) · [Vídeo explicativo](https://www.youtube.com/watch?v=1mVuE9t3RU0)

### Como o Nei fez no INEMA

Em 9 de dezembro de 2026, o INEMA colocou a regra comum no arquivo global do Claude. O Codex recebeu uma cópia derivada, com uma rotina que avisa quando a fonte muda. O bot v3 passou a mandar Claude e Codex lerem a mesma regra e usarem a mesma habilidade em cada tarefa.

No mesmo dia, uma auditoria mostrou que isso não bastava. O Codex tinha a regra certa e mesmo assim publicou 7 guias fora do padrão. A habilidade ainda apontava o modelo de página antigo, sessões abertas havia horas não releram a regra, a conferência não olhava a estrutura nova do guia e nada conferia nada antes do push. Por isso o método ganhou mais quatro peças:

1. **Uma trava no push.** O git roda a conferência antes de cada envio e barra o que sair do padrão. Vale para o Claude, o Codex, o bot e qualquer agendador, porque fica no git, e não em uma das IAs. A trava só vale o que a conferência mede: a nossa foi endurecida para olhar o padrão inteiro, e a exceção fica registrada e só vale para uma lista fechada de casos antigos.
2. **O mesmo gancho nos dois terminais.** Antes de rodar um comando, o Claude e o Codex passam pela mesma lista de travas, como a que barra modelo local sem aprovação. No Codex, o gancho novo precisa ser aprovado uma vez.
3. **A mesma regra de retorno.** Ao terminar, a resposta lista tudo o que falta do pedido e onde cada item fica: rodando sozinho, esperando no bot, no terminal ou com você. "Pode fechar o terminal" só vale quando nada depende da sessão.
4. **Uma conferência de drift das peças.** Além do texto das regras, ela confere as habilidades, os ganchos, a trava e o que o bot lê, e acusa a peça que ficou para trás. Uma auditoria diária mostra os repositórios do dia que saíram do padrão.

Junto com as peças veio uma limpeza: a habilidade passou a ter um modelo só, e o modelo antigo foi para uma pasta de histórico, onde nenhuma IA o pega por engano.

A trava registra, em cada envio, quem enviou e a versão da regra que estava valendo, e o modelo `modelos/github-padrao.yml` roda a mesma conferência no servidor, para o caso de alguém desligar a trava local.

O kit reproduz o método em escala pequena. Cada entrada usa o texto de `kit/PADRAO.md` e chama a mesma conferência. Mesmo padrão significa preservar os fatos e a estrutura combinada; a redação continua com cada modelo.

### Pedido para copiar

> Leia este README e o PLAYBOOK.md. Explique como a mesma regra, a mesma trava e o mesmo gancho chegam ao Claude, ao Codex e ao bot. Mostre o aviso de exemplo e o que a conferência consegue medir. Espere meu sim antes de instalar ou editar algo. Com meu sim, rode os testes e mostre onde eu poderia aplicar o método em uma tarefa recorrente minha.

## Quanto custa

O guia e o kit são gratuitos, e os testes no seu computador não gastam IA. Para gerar avisos, você precisa de conta no Claude ou no Codex. Com login de assinatura, o uso sai do limite do plano, sem cobrança por aviso. Confira o preço no site oficial.

- **🧠 IA:** Claude ou Codex escreve o aviso de quatro linhas, também quando o pedido vem do bot. Cada aviso gerado gasta um pouco do limite do seu plano.
- **⚙️ Programa, sem IA:** Conferência do aviso, testes, trava no push, gancho nos comandos e auditoria rodam em Python e git, sem gastar IA.
- **🔌 Serviço externo:** O kit não pede chave de API de IA. A conferência no GitHub é opcional e usa os limites da sua conta; confira o preço no site oficial.

## O que vem no kit

Este kit serve para fazer Claude, Codex e bot seguirem a mesma regra, com conferência antes da entrega e aviso quando uma peça fica para trás. Para isso, você recebe:

**As peças principais**

- **[Regra do aviso](kit/PADRAO.md)**: define as quatro linhas do aviso de manutenção e o que deve ser copiado sem mudar.
- **[Regra de retorno](kit/AVISOS.md)**: orienta a IA a dizer se terminou ou falhou, o que falta e com quem fica cada pendência.
- **[Gerador e conferidor de avisos](kit/aviso.py)**: pede o aviso ao Claude ou ao Codex e só entrega se formato, serviço, janela e canal estiverem certos.
- **[Trava no push](kit/trava/pre-push)**: roda a sua conferência antes do envio ao GitHub, barra se ela reprovar e registra quem enviou.
- **[Gancho nos comandos](kit/gancho.py)**: confere cada comando do Claude e do Codex e barra os da lista, como apagar a pasta inteira do usuário.
- **[Conferência das peças](kit/drift.py)**: mostra se falta ligar a regra, o gancho ou a trava, e se o texto do bot aponta as regras.
- **[Auditoria](kit/auditar.py)**: aponta peças em falta, liberações excepcionais e conferências além do tempo no registro da trava; não verifica aprovação humana.

**O que vem junto**

- **[Modelos para ligar tudo](modelos)**: trazem textos e ajustes prontos para Claude, Codex e bot, e a mesma conferência para rodar no GitHub.
- **[Caso de exemplo](kit/caso.json)**: traz um pedido fictício de manutenção para você testar e comparar com uma resposta de referência.
- **[Respostas de demonstração](provas)**: mostram avisos do Claude, do Codex e do bot para o mesmo pedido, e uma falha barrada.
- **[Playbook](PLAYBOOK.md)**: ensina a montar o método passo a passo, com pedidos prontos para a IA e o que conferir.
- **[Testes automáticos](tests)**: conferem o aviso, a trava, o gancho e a auditoria no seu computador, sem chamar a IA.

## Instalação técnica

Requer Python 3.10 ou mais recente e git. A verificação local usa a biblioteca padrão, sem dependências externas. Para gerar com IA, instale e autentique as CLIs `claude` e `codex` nas suas contas. O kit é gratuito; o uso das CLIs depende da sua conta. Nenhum serviço de mensagens é necessário no exercício.

```bash
git clone https://github.com/inematds/ia-mesmo-padrao.git
cd ia-mesmo-padrao
python3 -m unittest discover -s tests -v
python3 kit/aviso.py conferir kit/caso.json kit/exemplo.txt
```

Peças do método:

| Peça | Arquivo | Liga como |
|---|---|---|
| Regra | `kit/PADRAO.md` | `modelos/CLAUDE.md` e `modelos/AGENTS.md` |
| Regra de retorno | `kit/AVISOS.md` | os mesmos dois modelos e o prompt do bot |
| Trava no push | `kit/trava/pre-push` + `.padrao-confere` | `git config core.hooksPath kit/trava` |
| Gancho nos comandos | `kit/gancho.py` + `kit/travas.json` | `modelos/claude-settings.json` e `modelos/codex-hooks.json` |
| Conferência de drift | `kit/drift.py` | `python3 kit/drift.py . --bot <prompt-do-bot>` |

O modo de bot usa a mesma execução chamada por um recebimento local. Para conectar o seu bot, veja o [passo 4 do playbook](PLAYBOOK.md#4-ligue-o-bot-existente).

## O processo, do início ao fim

1. 🧠 Você escolhe uma tarefa recorrente e registra as regras em `kit/PADRAO.md`. Para tirar dúvida sobre a tarefa do exercício, abra `kit/caso.json`.
2. 🤖 O Claude gera e o programa confere. Rode `python3 kit/aviso.py claude kit/caso.json`.
3. 🤖 O Codex gera e o programa confere. Rode `python3 kit/aviso.py codex kit/caso.json`.
4. ⚙️ A entrada do bot usa a mesma regra com o motor indicado. Rode `python3 kit/aviso.py bot kit/caso.json --motor claude`. Troque por `--motor codex` para provar a outra rota.
5. 🧠 Você liga a trava no push: `git config core.hooksPath kit/trava` e o comando de conferência em `.padrao-confere`. Depois do próximo `git push`, o arquivo `.git/padrao-trava.log` mostra a linha da conferência: é o sinal de que a trava está ligada.
6. 🧠 Você liga o mesmo gancho nos dois terminais e põe a regra na raiz do projeto. Os comandos abaixo só copiam o que ainda não existe; se você já tem `.claude/settings.json` ou `.codex/hooks.json`, junte o bloco `hooks` do modelo ao seu arquivo em vez de copiar:
   ```bash
   mkdir -p .claude .codex
   [ -f CLAUDE.md ] || cp modelos/CLAUDE.md CLAUDE.md
   [ -f AGENTS.md ] || cp modelos/AGENTS.md AGENTS.md
   [ -f .claude/settings.json ] || cp modelos/claude-settings.json .claude/settings.json
   [ -f .codex/hooks.json ] || cp modelos/codex-hooks.json .codex/hooks.json
   ```
   No Codex, aprove o gancho uma vez com `/hooks`.
7. ⚙️ A conferência de drift diz se alguma peça ficou para trás. O kit traz um prompt de bot de exemplo: `python3 kit/drift.py . --bot modelos/bot-prompt.md`. A última linha deve ser "Terminei"; cada `[falta]` diz qual peça corrigir. Antes do passo 6 é normal ver `[falta]`: são as peças que você ainda não ligou.
8. 🧠 Você lê o impacto e confere se ele é fiel ao pedido. A checagem local valida a estrutura, o serviço, a janela e o canal de acompanhamento. A fidelidade do resumo ainda merece revisão humana.
9. ⚙️ Ao alterar o padrão, rode `python3 -m unittest discover -s tests -v` e repita o mesmo caso nas três entradas. Os avisos de estado seguem [a regra compartilhada](kit/AVISOS.md).
10. ⚙️ Para auditar, rode `python3 kit/auditar.py . --bot modelos/bot-prompt.md` (veja "Como auditar" abaixo). Agende o comando para acompanhar sempre.

## Como auditar

Um comando responde as cinco perguntas de auditoria e dá um relatório só:

```bash
python3 kit/auditar.py . --bot <prompt-do-seu-bot>
```

| Pergunta | O que o relatório olha | Sinal de problema |
|---|---|---|
| Alguma peça ficou para trás? | A conferência de drift: regra, gancho e trava em cada entrada | `[falta] peça fora do lugar` |
| A conferência passa agora? | Roda o comando de `.padrao-confere` | `[falta] conferência reprova agora` |
| Quem enviou o quê? | O log da trava, `.git/padrao-trava.log`, contado por agente e resultado | Agente que nunca aparece: ele não passa pela trava (o bot só aparece pelo nome com `PADRAO_AGENTE=bot`; sem isso, sai como o motor que rodou) |
| Alguém entregou com a regra velha? | O `padrao=` de cada envio aceito contra o hash atual do `kit/PADRAO.md` | `[aviso] … versão antiga da regra`: reabra a sessão daquele agente |
| Alguém furou a trava? | `LIBERADO` e `tempo-esgotado` no log, e se existe a conferência no servidor | `[aviso] trava furada` com o motivo; `[aviso] sem conferência no servidor` |

`[falta]` reprova (o comando sai 1); `[aviso]` pede atenção, mas não reprova. Um push que não aparece no log foi feito com a trava desligada: a conferência no servidor (GitHub Actions) mostra se aquele envio passou. A fidelidade do conteúdo ao pedido não é medida pelo programa: revise uma amostra das entregas. Para auditar sempre, agende o comando (cron, systemd ou o agendador do seu bot) e mande o relatório para onde você lê.

## Evidência

Os 22 testes cobrem a regra compartilhada nas três entradas, formato, dados alterados, entrada inválida, variação de redação, bloqueio da saída reprovada, a trava de push (barra, passa, liberação registrada e hook local preservado), o gancho igual para os formatos do Claude e do Codex e a conferência de drift (tudo no lugar e peça faltando), o registro de quem enviou com a versão da regra, a conferência no servidor e a auditoria (projeto em ordem, furo da trava, regra velha e conferência reprovada). O guia é a trilha de aprendizado, o playbook ensina a adaptação e o repositório contém o kit funcional.
