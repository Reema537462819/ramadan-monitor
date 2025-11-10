import asyncio
import logging
from telethon import TelegramClient, events

API_ID = 33054761
API_HASH = '56835e1276073c6d61ee6dfb21e3804c'
SESSION_NAME = 'shaher_session'

KEYWORDS = ['يحل', 'يساعدني', 'ابغى', 'يسوي']
TARGET_GROUP_USERNAME = 'Reema537462819'

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

@client.on(events.NewMessage(incoming=True))
async def handler(event):
    if not event.is_group and not event.is_channel:
        return

    message = event.message.message
    if not message:
        return

    found_keywords = [kw for kw in KEYWORDS if kw in message]
    if not found_keywords:
        return

    try:
        sender = await event.get_sender()
        sender_name = sender.username or sender.first_name or "غير معروف"

        chat = await event.get_chat()
        chat_title = chat.title or "مجموعة غير معروفة"
        chat_link = f"https://t.me/{chat.username}" if hasattr(chat, 'username') and chat.username else f"مجموعة: {chat_title}"

        alert_text = (
            f"🔔 **كلمة مفتاحية وردت!**\n\n"
            f"📌 **النص:**\n{message}\n\n"
            f"👤 **المرسل:** @{sender_name}\n"
            f"🔗 **من المجموعة:** {chat_link}\n"
            f"🕒 **الوقت:** {event.message.date.strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"🔖 **الكلمات:** {', '.join(found_keywords)}"
        )

        await client.send_message(TARGET_GROUP_USERNAME, alert_text, parse_mode='markdown')
        logger.info(f"✅ أُرسل تنبيه: '{found_keywords[0]}' إلى @{TARGET_GROUP_USERNAME}")

    except Exception as e:
        logger.error(f"❌ خطأ في معالجة الرسالة: {e}")

async def main():
    print("🔄 جاري الاتصال بحسابك الشخصي على تليجرام...")
    await client.start()
    print("✅ تم الدخول بنجاح!")
    print(f"📡 يبدأ مراقبة المجموعات... ويرسل التنبيهات إلى @{TARGET_GROUP_USERNAME}")
    await client.run_until_disconnected()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 تم إيقاف المراقبة.")
