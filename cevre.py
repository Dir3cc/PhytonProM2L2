import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="", intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

recycle_map = {
    "pet şişe": "Plastik kutusuna atabilirsin.",
    "plastik": "Plastik kutusuna atabilirsin.",
    "cam şişe": "Cam kutusuna atabilirsin.",
    "cam": "Cam kutusuna atabilirsin.",
    "kağıt": "Kağıt kutusuna atabilirsin.",
    "karton": "Kağıt/karton kutusuna atabilirsin.",
    "metal": "Metal kutusuna atabilirsin.",
    "konserve": "Metal kutusuna atabilirsin.",
    "pil": "Atık pil kutusuna atmalısın.",
}

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    text = message.content.lower()

    if text in recycle_map:
        await message.channel.send(recycle_map[text])

    await bot.process_commands(message)

bot.run("X")