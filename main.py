
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.voice_states = True

bot = commands.Bot(command_prefix="NBZ!", intents=intents)


@bot.event
async def on_ready():
    print(f"NBZ conectado como {bot.user}")


@bot.command()
async def msg(ctx):
    await ctx.send("O sistema de mensagens do NBZ está sendo preparado!")


@bot.command()
async def tempo(ctx):
    await ctx.send("O sistema de tempo em call do NBZ está sendo preparado!")


# O token será configurado separadamente.
