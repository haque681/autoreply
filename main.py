from telethon import TelegramClient, events
import asyncio
import time

# =============================
# তোমার ৩টা অ্যাকাউন্টের তথ্য এখানে বসাও
# =============================
ACCOUNTS = [
    {
        "session": "account1",
        "api_id": 33466776,
        "api_hash": "6680d18d46e9bec6529af7b559cd710c",
        "phone": "+8801758507164"
    },
    {
        "session": "account2",
        "api_id": 33466776,
        "api_hash": "6680d18d46e9bec6529af7b559cd710c",
        "phone": "+8801789180351"
    },
    {
        "session": "account3",
        "api_id": 37868240,
        "api_hash": "01acf327ead2e1c9bcfa1aa6b8382453",
        "phone": "+8801733604025"
    },
]

AUTO_REPLY = """
🔔 আমি এখন অফলাইন আছি।

আপনার মেসেজ পেয়েছি ✅
অনলাইনে ফিরলে রিপ্লাই করবো।

📝 জরুরি হলে বিস্তারিত লিখুন।
"""

replied_users = {}

async def start_client(acc):
    client = TelegramClient(acc["session"], acc["api_id"], acc["api_hash"])

    @client.on(events.NewMessage(incoming=True, func=lambda e: e.is_private))
    async def handler(event):
        sender_id = event.sender_id
        now = time.time()

        if sender_id in replied_users:
            if now - replied_users[sender_id] < 3600:
                return

        replied_users[sender_id] = now
        await event.reply(AUTO_REPLY)
        print(f"✅ {acc['phone']} → রিপ্লাই গেছে")

    await client.start(phone=acc["phone"])
    print(f"🟢 চালু: {acc['phone']}")
    await client.run_until_disconnected()

async def main():
    await asyncio.gather(*[start_client(acc) for acc in ACCOUNTS])

asyncio.run(main())
