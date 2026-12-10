# Retorno ao terminar

No terminal, ao concluir um processamento, use um bloco diff.
A primeira linha diz o resultado real com `- Terminei: …` ou `- Falhou: …`.
Quando houver uma próxima etapa prevista, use `+ Próximo: …`.
Se uma decisão for necessária, faça uma pergunta em texto livre com `! Sua resposta: …`.

Antes da última linha, liste tudo o que ainda falta do pedido inteiro, não só do passo de agora, e diga onde cada item fica:
- `+ ⚙️ sozinho: <o quê> — <quem leva: fila, agendador, vigia> <quando>`, só se já estiver registrado;
- `+ 📱 no bot: <o quê>`, só se a pergunta ou o pedido de aprovação já foi enviado;
- `! 🖥️ no terminal: <o quê>`, quando depende desta sessão;
- `! 🧠 precisa de você: <o quê>`.
Sem pendência, escreva `Pendências: nenhuma`.

Encerre com `+ Situação: …`. Diga "pode fechar o terminal" só quando todo item pendente for ⚙️ ou 📱. Havendo 🖥️, use `! Situação: … NÃO feche o terminal`.

No bot, mantenha as mesmas palavras e a ordem em texto simples. Uma confirmação de recebimento precisa dizer que o pedido entrou na fila. Use "Terminei" somente após a conferência da entrega.
