import os
import asyncio
import logging
from dotenv import load_dotenv

import discord
from discord.ext import commands

# تحميل التوكنات من ملف .env
load_dotenv()
TOKENS = [v for k, v in os.environ.items() if k.startswith("DISCORD_TOKEN_")]

if not TOKENS:
    raise RuntimeError("لا يوجد أي توكنات DISCORD_TOKEN_X في ملف .env")

# إعداد اللوج
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler("bot.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

def create_bot(token: str, index: int):
    """ينشئ بوت جديد بتوكن معين"""
    intents = discord.Intents.default()
    intents.message_content = True
    bot = commands.Bot(command_prefix=f"!{index}", intents=intents)

    @bot.event
    async def on_ready():
        logging.info(f"[BOT {index}] تم تسجيل الدخول كـ {bot.user} (ID: {bot.user.id})")
        await bot.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="محمد عمك "
            )
        )

    @bot.command()
    async def ping(ctx: commands.Context):
        await ctx.send(f"[BOT {index}] Pong! {round(bot.latency * 1000)}ms")

    @bot.event
    async def on_message(message: discord.Message):
        if message.author.bot:
            return
        if message.content.strip().lower() == "مرحبا":
            await message.channel.send(f"[BOT {index}] هلا! ✨")
        await bot.process_commands(message)
    return bot, token

async def run_all_bots():
    bots = [create_bot(token, i+1) for i, token in enumerate(TOKENS)]

    tasks = []
    for bot, token in bots:
        tasks.append(asyncio.create_task(start_bot(bot, token)))

    await asyncio.gather(*tasks)

async def start_bot(bot, token):
    while True:
        try:
            await bot.start(token, reconnect=True)
        except Exception:
            logging.exception("أحد البوتات توقّف بسبب خطأ — سيُعاد تشغيله بعد 10 ثوانٍ…")
            await asyncio.sleep(10)

if __name__ == "__main__":
    try:
        asyncio.run(run_all_bots())
    except KeyboardInterrupt:
        logging.info("تم إيقاف جميع البوتات يدوياً")
