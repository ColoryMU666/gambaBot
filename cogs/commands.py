import discord
from discord.ext import commands

class Commands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.model = bot.model
        self.playingRoulette = False
    
    @commands.command(aliases=["points", "money", "wealth"])
    async def tab(self, ctx):
        await ctx.reply(f"{self.model.__str__()}")

    @commands.command()
    async def roulette(self, ctx):
        self.playingRoulette = True
        await ctx.reply(f"Now playing roulette. Awaiting bets.")
    
    @commands.command()
    async def bet(self, ctx, value : int):
        if self.model.place_bet(ctx.author, value):
            await ctx.reply("Your bet has been registered")
        else:
            await ctx.reply("You are to poor to bet that amount of points")

    @bet.error
    async def bet_error(self, ctx, error):
        if isinstance(error, commands.BadArgument):
            await ctx.reply("The bet should be an integer.")
        elif isinstance(error, commands.MissingRequiredArgument):
            await ctx.reply("You should use : `!bet <amount>`")
        

async def setup(bot):
    await bot.add_cog(Commands(bot))