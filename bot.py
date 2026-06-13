import asyncio
import logging
from telethon import TelegramClient, events
import os

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
log = logging.getLogger(__name__)

API_ID = int(os.environ.get("API_ID", 2040))
API_HASH = os.environ.get("API_HASH", "b18441a1ff607e10a989891a5462e627")
TARGET_CHANNEL = os.environ.get("TARGET_CHANNEL", "@mihan_proje")
MY_MESSAGE = os.environ.get("MY_MESSAGE", "سلام! پروژه تون رو دیدم، در این حوزه تخصص دارم و آماده همکاری هستم. برای هماهنگی بیشتر پیام بدید")
DELAY_SECONDS = int(os.environ.get("DELAY_SECONDS", 8))
SESSION = os.environ.get("SESSION", "")

client = TelegramClient("my_account", API_ID, API_HASH)

@client.on(events.NewMessage(chats=TARGET_CHANNEL))
async def on_new_project(event):
    log.info("پست جدید در کانال!")
    await asyncio.sleep(DELAY_SECONDS)
    try:
        await event.reply(MY_MESSAGE)
        log.info("پیام ارسال شد")
    except Exception as e:
        log.error(f"خطا: {e}")

async def main():
    await client.start()
    log.info("ربات شروع شد - منتظر پروژه جدید...")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
  
