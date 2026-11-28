import os
import asyncio
import discord
from discord.ext import commands, tasks

# Configure estas variáveis no Railway:
# DISCORD_TOKEN = token do bot
# BUMP_CHANNEL_ID = ID do canal que receberá o lembrete

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
BUMP_CHANNEL_ID = os.getenv("BUMP_CHANNEL_ID")

if not DISCORD_TOKEN:
    raise RuntimeError("A variável DISCORD_TOKEN não foi configurada.")

if not BUMP_CHANNEL_ID or not BUMP_CHANNEL_ID.isdigit():
    raise RuntimeError("Configure BUMP_CHANNEL_ID com o ID numérico do canal.")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Bot conectado: {bot.user} (ID: {bot.user.id})")
    if not bump_reminder.is_running():
        bump_reminder.start()


@tasks.loop(hours=2)
async def bump_reminder():
    channel = bot.get_channel(int(BUMP_CHANNEL_ID))

    if channel is None:
        try:
            channel = await bot.fetch_channel(int(BUMP_CHANNEL_ID))
        except discord.HTTPException as error:
            print(f"Não consegui encontrar o canal: {error}")
            return

    try:
        await channel.send("/bump")
        print("Lembrete /bump enviado.")
    except discord.Forbidden:
        print("O bot não tem permissão para enviar mensagens nesse canal.")
    except discord.HTTPException as error:
        print(f"Erro ao enviar lembrete: {error}")


@bump_reminder.before_loop
async def before_bump_reminder():
    await bot.wait_until_ready()
    # O primeiro lembrete também será enviado após 2 horas.
    await asyncio.sleep(2 * 60 * 60)


bot.run(DISCORD_TOKEN)
