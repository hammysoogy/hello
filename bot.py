import os
import discord
from discord.ext import commands
from discord import app_commands

# Load your token from environment variable
TOKEN = os.getenv("DISCORD_TOKEN")

# Set up bot
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# When bot starts
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")
    try:
        synced = await bot.tree.sync()  # Sync slash commands
        print(f"📘 Synced {len(synced)} command(s)")
    except Exception as e:
        print(f"❌ Sync failed: {e}")

# Slash command /hello
@bot.tree.command(name="hello", description="Say hello!")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(f"👋 Hello, {interaction.user.name}!")

# Run bot
if TOKEN is None:
    print("⚠️ ERROR: DISCORD_TOKEN environment variable not set.")
else:
    bot.run(TOKEN)
