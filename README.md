# Bot de lembrete /bump

Bot simples para enviar somente `/bump` no canal configurado, a cada 2 horas.
Ele NÃO executa o bump no DISBOARD; apenas publica o lembrete para você fazer manualmente.

## Arquivos
- `main.py` — código do bot
- `requirements.txt` — dependência
- `Procfile` — comando de inicialização Railway

## Deploy no Railway
1. Crie um bot em https://discord.com/developers/applications e convide-o ao servidor.
2. Envie estes arquivos para um repositório GitHub.
3. No Railway, crie um serviço a partir do repositório.
4. Em Variables, configure:
   - `DISCORD_TOKEN`: token do bot
   - `BUMP_CHANNEL_ID`: ID numérico do canal
5. Deploy.

## Permissões do bot
No canal escolhido, permita:
- View Channel
- Send Messages

Ative o modo desenvolvedor no Discord para copiar o ID do canal.

## Observação
O primeiro `/bump` será enviado 2 horas depois que o bot iniciar; depois, a cada 2 horas.
