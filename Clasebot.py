import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def adios(ctx):
    await ctx.send(f'Hasta luego!')

@bot.command()
async def repeat(ctx, r:int, *, message:str):
    for _ in range(r):
        await ctx.send(message)

@bot.command()
async def suma(ctx, n1: int, n2: int):
    await ctx.send(f'La suma de {n1} y {n2} es {n1 + n2}')

bot.run("0") #Ponga aquí el toque de su propio bot                       
