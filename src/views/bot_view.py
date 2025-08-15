import discord
from discord.ext import commands

from src.views.cogs.general_cog import GeneralCog
from src.views.cogs.moderation_cog import ModerationCog

def create_bot(command_prefix: str, general_vm, moderation_vm) -> commands.Bot:
    intents = discord.Intents.default()
    intents.message_content = True

    bot = commands.Bot(command_prefix=command_prefix, intents=intents)

    @bot.event
    async def on_ready():
        msg = await general_vm.on_ready_message()
        print(msg)
import discord
from discord.ext import commands

from src.views.cogs.general_cog import GeneralCog
from src.views.cogs.moderation_cog import ModerationCog

def create_bot(command_prefix: str, general_vm, moderation_vm) -> commands.Bot:
    intents = discord.Intents.default()
    intents.message_content = True

    bot = commands.Bot(command_prefix=command_prefix, intents=intents)

    @bot.event
    async def on_ready():
        msg = await general_vm.on_ready_message()
        print(msg)

    async def setup_hook():
        # discord.py add_cog is synchronous
        bot.add_cog(GeneralCog(bot, general_vm))
        bot.add_cog(ModerationCog(bot, moderation_vm))

    # For discord.py>=2.0 use bot.setup_hook coroutine
    bot.setup_hook = setup_hook  # type: ignore[attr-defined]
    return bot
    async def setup_hook():
        await bot.add_cog(GeneralCog(bot, general_vm))
        await bot.add_cog(ModerationCog(bot, moderation_vm))

    # For discord.py>=2.0 use bot.setup_hook coroutine
    bot.setup_hook = setup_hook  # type: ignore[attr-defined]
    return bot
