import discord
from discord.ext import commands
import discord
from discord.ext import commands

class ModerationCog(commands.Cog):
    def __init__(self, bot: commands.Bot, vm) -> None:
        self.bot = bot
        self.vm = vm

    @commands.command(name="warn", help="Warn a member by mention or ID")
    @commands.has_permissions(manage_messages=True)
    async def warn(self, ctx: commands.Context, member: discord.Member):
        response = await self.vm.warn_member(member.id)
        await ctx.send(response)
class ModerationCog(commands.Cog):
    def __init__(self, bot: commands.Bot, vm) -> None:
        self.bot = bot
        self.vm = vm

    @commands.command(name="warn", help="Warn a member by mention or ID")
    @commands.has_permissions(manage_messages=True)
    async def warn(self, ctx: commands.Context, member: discord.Member):
        response = await self.vm.warn_member(member.id)
        await ctx.send(response)
