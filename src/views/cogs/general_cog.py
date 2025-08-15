from discord.ext import commands
from discord.ext import commands

class GeneralCog(commands.Cog):
    def __init__(self, bot: commands.Bot, vm) -> None:
        self.bot = bot
        self.vm = vm

    @commands.command(name="ping", help="Check bot latency/status")
    async def ping(self, ctx: commands.Context):
        response = await self.vm.ping()
        await ctx.send(response)
class GeneralCog(commands.Cog):
    def __init__(self, bot: commands.Bot, vm) -> None:
        self.bot = bot
        self.vm = vm

    @commands.command(name="ping", help="Check bot latency/status")
    async def ping(self, ctx: commands.Context):
        response = await self.vm.ping()
        await ctx.send(response)
