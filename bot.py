import os
from dotenv import load_dotenv
import discord
from discord import app_commands
from discord.ext import commands
import random


# .env 読み込みしろよがき　ころすぞ
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN が見つかりません")

# Intents
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# ===== トリガーと返信の対応表 =====
TRIGGER_REPLY_MAP = {
    (
        "イキスギィ",
        "イクイク",
        "ンアーッ",
        "枕がデカすぎます",
    ): [
        "アリス 淫夢はもうやめなって！ キヴォトスでは淫夢ごっこは恥ずかしいんだよ！",
    ],

    (
        "バッチェ冷えてますよ",
        "淫夢はキヴォトスで流行ってる",
        "はっきりわかんですね",
    ): [
        "やめなって言ってるでしょ!!",
    ],

    (
        "モモイ",
        "才羽",
        "saiba",
        "momoi",
        "ﾓﾓｲ",
    ): [
        "ブルーアーカイブ！",
        "これから、すっごく面白い物語が始まるよ！",
        "ゲーム～ゲーム～ゲームがやりたい～",
        "やった！クリア！！",
        "おかえり、先生！早く任務を始めよう！",
    ],

    (
        "アリス",
        "天童",
        "arisu",
        "tendou",
    ): [
        "ｷｳﾞｫﾄｽのﾎﾓｶﾞｷ",
    ],

    (
        "暇人",
    ): [
        "ｸｿｶﾞｷ",
    ],

    (
        "もぜろ",
        "mozero",
    ): [
        "モモイ知ってます！神武以来の大天才2です！",
    ],
}


@bot.event
async def setup_hook():
    guild_id = os.getenv("DISCORD_GUILD_ID")
    if guild_id:
        await bot.tree.sync(guild=discord.Object(id=int(guild_id)))
    else:
        await bot.tree.sync()

@bot.event
async def on_ready():
    print("================================")
    print(f"Logged in as: {bot.user}")
    print("Bot is ONLINE")
    print("================================")

@bot.tree.command(name="reply", description="キーワードに反応して返答します")
@app_commands.describe(reply="トリガーとなる文章")
async def reply_command(interaction: discord.Interaction, reply: str):
    for triggers, replies in TRIGGER_REPLY_MAP.items():
        if any(word in reply for word in triggers):
            response = random.choice(replies)
            await interaction.response.send_message(response)
            return
    await interaction.response.send_message("該当するトリガーがありません。")


# ヘルプ
@bot.tree.command(name="help", description="ヘルプを表示します")
async def help_command(interaction: discord.Interaction):
    trigger_list = sorted({word for triggers in TRIGGER_REPLY_MAP for word in triggers})
    trigger_text = " / ".join(trigger_list)
    if len(trigger_text) > 1800:
        trigger_text = trigger_text[:1800] + "..."

    message = (
        "使い方:\n"
        "/reply reply: <テキスト> で反応します\n"
        "現在のトリガー:\n"
        f"{trigger_text}"
    )
    await interaction.response.send_message(message)



bot.run(TOKEN)

##　めちゃくちゃのどがイタインデスヨ！

