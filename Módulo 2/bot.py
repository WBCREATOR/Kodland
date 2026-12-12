
import discord
from discord.ext import commands

import random
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)


@bot.event
async def en_linea():
    print(f'Tu bot {bot.user} está en línea')


@bot.command()
async def saludo(ctx):
    await ctx.send('Hola')


@bot.command()
async def despedirse(ctx, *, mensaje: str):
    mensaje = mensaje.lower().strip()

    if 'chao' in mensaje:
        await ctx.send('Chao')

    elif 'hastaluego' in mensaje or 'hasta luego' in mensaje:
        await ctx.send('Hasta luego')

    else:
        await ctx.send('Vemos')


@bot.command()
async def mem(ctx, *, mensaje: str):
    mensaje = mensaje.lower().strip()
    
    with open(f'images/meme_{mensaje}.jpg', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def meme_aleatorio(ctx):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

token = ""
bot.run(token)
