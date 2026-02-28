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
MIDORI_LINES = [
    "ブルーアーカイブ。",
    "最高のプレイで先生をお手伝いしますね。",
    "へえ……\nこのゲーム、\n面白い。",
    "うーん、あのゲームの\n続編が出たらしいけど……\nよし！アルバイトしよう！",
    "もう少し大人に\nなったら……\n髪を伸ばして\nみようかな。",
    "お願いだから\n……出て……\n出て……出た！",
    "よし。\nこのままいけば\n……クリア！",
    "ようこそ、先生。\n今日もよろしくお願いします。",
    "ベストを尽くします。\n先生と私の今日が、\n意味のある一日になるように。",
    "ゲーム開発部の\n子たちが心配ですね。",
    "私は先生と一緒に\nいるから……いいですけど。",
    "あっ、先生もうちの\nゲームやってみたんですよね？\nどこが一番面白かったですか？",
    "もっと美しいものを\n描きたいです。そのためには……\nたくさんの経験が必要です。",
    "先生も、手伝ってくれますか？",
    "私は絵を描く時、\n「萌え」だけではなく\n「愛おしさ」も込めたいです。",
]
   

TRIGGER_REPLY_MAP = {
    ("midori", "ミドリ"): MIDORI_LINES,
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



@bot.tree.command(name="midori", description="ミドリがしゃべるよ！")
async def midori_command(interaction: discord.Interaction):
    line = random.choice(MIDORI_LINES)
    await interaction.response.send_message(line)


# ヘルプ
@bot.tree.command(name="help", description="先生を助けます！")
async def help_command(interaction: discord.Interaction):
    trigger_list = sorted({word for triggers in TRIGGER_REPLY_MAP for word in triggers})
    trigger_text = " / ".join(trigger_list)
    if len(trigger_text) > 1800:
        trigger_text = trigger_text[:1800] + "..."

    message = (
        "使い方:\n"
        "/reply text: <テキスト> で反応します\n"
        "/midori でミドリの台詞を表示します\n"
        "現在のトリガー:\n"
        f"{trigger_text}"
    )
    await interaction.response.send_message(message)



bot.run(TOKEN)

##　めちゃくちゃのどがイタインデスヨ！


