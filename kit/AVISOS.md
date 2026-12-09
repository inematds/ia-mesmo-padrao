# Retorno ao terminar

No terminal, ao concluir um processamento, use um bloco diff.
A primeira linha diz o resultado real com `- Terminei: …` ou `- Falhou: …`.
Quando houver uma próxima etapa prevista, use `+ Próximo: …`.
Se uma decisão for necessária, faça uma pergunta em texto livre com `! Sua resposta: …`.
Encerre com `+ Situação: …` e diga se o terminal pode ser fechado.

No bot, mantenha as mesmas palavras e a ordem em texto simples. Uma confirmação de recebimento precisa dizer que o pedido entrou na fila. Use "Terminei" somente após a conferência da entrega.
