import discord
from discord.ext import commands
from config import TOKEN
import commands.beauty_contest as beauty_contest

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Logged in as {bot.user}")

# טוען פקודות
async def setup():
    await beauty_contest.setup(bot)

bot.loop.create_task(setup())

bot.run(TOKEN)