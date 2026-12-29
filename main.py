import discord
from discord.ext import commands

TOKEN = "...discord token"

ROLE_NAME = "Гражданин"
CHANNEL_ID = 1586310287097593957

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Организация | 01 запущен: {bot.user}")

@bot.command()
@commands.has_permissions(administrator=True)
async def verify(ctx):
    channel = bot.get_channel(CHANNEL_ID)

    if channel is None:
        await ctx.send("Канал не найден.")
        return

    message = await channel.send(
        "🔐 **ВЕРИФИКАЦИЯ**\n"
        "Нажмите ✅, чтобы получить доступ к серверу."
    )
    await message.add_reaction("✅")

@bot.event
async def on_raw_reaction_add(payload):
    if payload.member is None or payload.member.bot:
        return

    if str(payload.emoji) != "✅":
        return

    guild = bot.get_guild(payload.guild_id)
    if guild is None:
        return

    role = discord.utils.get(guild.roles, name=ROLE_NAME)
    member = guild.get_member(payload.user_id)

    if role and member:
        await member.add_roles(role, reason="Верификация")

bot.run(TOKEN)