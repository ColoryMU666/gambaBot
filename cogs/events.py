import discord
from discord.ext import commands

class Events(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.model = bot.model

    @commands.Cog.listener()
    async def on_ready(self):
        print(f"Ready to gamble")

    @commands.Cog.listener()
    async def on_message(self, msg):
        if msg.author.bot:
            return
        elif not msg.content.startswith("!"):
            self.model.add_points(msg.author, len(msg.content))
    
async def setup(bot):
    await bot.add_cog(Events(bot=bot))