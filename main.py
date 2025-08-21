import os
from pyrogram import Client, filters
from pytgcalls import PyTgCalls, idle
from pytgcalls.types.input_stream import InputStream
from pytgcalls.types.input_stream.fft import AudioPiped

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")

app = Client("music_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)
pytg = PyTgCalls(app)

@app.on_message(filters.command("start") & filters.private)
async def start(client, message):
    await message.reply_text("🎶 أهلاً! أنا بوت تشغيل الميوزك على تليجرام.\nاستخدم /play للبدء.")

@app.on_message(filters.command("play") & filters.group)
async def play(client, message):
    if len(message.command) < 2:
        return await message.reply_text("❌ اكتب: /play رابط او اسم اغنية")
    query = message.text.split(None, 1)[1]
    await message.reply_text(f"🔎 جاري البحث عن: {query}")

    import yt_dlp
    with yt_dlp.YoutubeDL({'format': 'bestaudio'}) as ydl:
        info = ydl.extract_info(query, download=False)
        url = info['url']

    chat_id = message.chat.id
    await pytg.join_group_call(chat_id, InputStream(AudioPiped(url)))
    await message.reply_text("▶️ بدأ التشغيل!")

async def main():
    await app.start()
    await pytg.start()
    print("✅ البوت شغال ...")
    await idle()

import asyncio
asyncio.run(main())
