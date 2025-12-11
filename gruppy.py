import asyncio
from telethon import TelegramClient
from telethon.tl.functions.messages import CreateChatRequest

# -----------------------------
#   НАСТРОЙКИ
# -----------------------------

API_ID = тут вставляете
API_HASH = "тут вставляете ВНУСТРИ КОВЫЧЕК"
SESSION_NAME = "group_creator_session"

GROUP_COUNT = 40  # сколько групп создавать
GROUP_BASE_NAME = "hz"  # базовое название


# -----------------------------
#  СОЗДАНИЕ ОДНОЙ ГРУППЫ
# -----------------------------

async def create_group(client, name):
    try:
        result = await client(CreateChatRequest(
            users=[],        # можно добавить юзернеймы сюда
            title=name
        ))
        chat = result.chats[0]
        print(f"📌 Группа создана: {name} | ID: {chat.id}")
        return chat
    except Exception as e:
        print("❌ Ошибка создания группы:", e)
        return None


# -----------------------------
#  ГЛАВНАЯ ЛОГИКА
# -----------------------------

async def main():
    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    await client.start()
    print("✓ Авторизация успешна (session-file)")

    print(f"\n🚀 Запускаю создание {GROUP_COUNT} групп...\n")

    for i in range(1, GROUP_COUNT + 1):
        name = f"{GROUP_BASE_NAME}_{i}"
        await create_group(client, name)
        await asyncio.sleep(0.5)  # безопасная задержка

    print("\n🎉 Группы успешно созданы!")


# -----------------------------

if __name__ == "__main__":
    asyncio.run(main())