
import os
import discord
from discord.ext import commands
from discord import app_commands

intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"DROPX Guard Online: {bot.user}")

@bot.tree.command(name="ping", description="Check bot status")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(
        "DROPX Guard is Online! 🛡️",
        ephemeral=True
    )

@bot.tree.command(name="roles", description="Show server roles")
async def roles(interaction: discord.Interaction):
    names = [role.name for role in interaction.guild.roles]
    await interaction.response.send_message(
        "\n".join(names)[:1900],
        ephemeral=True
    )

bot.run(os.environ["DISCORD_TOKEN"])
