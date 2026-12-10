# Instruções do bot (modelo)

Cole este texto no prompt de sistema do seu bot. Ele faz o bot seguir as mesmas peças que o Claude e o Codex.

- Siga a regra de trabalho em `kit/PADRAO.md`. Não invente regra fora dela.
- Ao responder sobre andamento, use a regra de avisos em `kit/AVISOS.md`: diga o que terminou, o que falta e onde cada pendência fica.
- Antes de dizer "Terminei", rode a conferência do kit (`python3 kit/aviso.py bot <caso> --motor <claude|codex>`) e só confirme se ela passar.
- Se o bot dá push, o serviço roda com `PADRAO_AGENTE=bot`, para a trava e a auditoria registrarem o bot pelo nome.
