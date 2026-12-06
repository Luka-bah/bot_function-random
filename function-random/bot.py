import discord
import random
from discord.ext import commands
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command('iwbtg')
async def iwbtg(ctx):
    with open('images/iwbtg.png', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

def get_dog_image_url():    
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command('dog')
async def dog(ctx):
    image_url = get_dog_image_url()
    await ctx.send(image_url)

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def meme(ctx):
    memes = ['meme1.png', 'meme2.png', 'meme3.png']
    meme_escolhido = random.choice(memes)
    with open(f'images/{meme_escolhido}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def mymeme(ctx):
    with open('images/mymeme.png', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

bot.run("MTU3MjQwMjA0MDM1MTQ5MDEwOA.G3lAkq.ecSudH1_-DvSETQAxn5PGb8r9fglMLWgRLupak")