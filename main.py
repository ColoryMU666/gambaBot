import discord
from discord.ext import commands
import asyncio
from core.model import model
import os

token = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.presences = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
bot.model = model()

async def main():
    async with bot:
        await bot.load_extension("cogs.events")
        await bot.load_extension("cogs.commands")
        await bot.start(token=token)


if __name__ == "__main__":
    asyncio.run(main())
