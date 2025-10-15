import os
import asyncio
from dotenv import load_dotenv
from telethon.sync import TelegramClient
from telethon.tl.types import InputPeerSelf
import shutil
from datetime import datetime

load_dotenv()

# !CREATE .env file in project directory with those names and your specific values!
API_ID = os.getenv("API_ID")
API_HASH = os.getenv("API_HASH")
FOLDER_PATH = os.getenv("FOLDER_PATH")

client = TelegramClient("Session", API_ID, API_HASH)
# client.start() only first time


def zip_folder(folder_path):
    """Compresses directory in .zip and saves in /tmp as temporary file, then if sent, deletes /tmp copy"""
    if os.path.exists(folder_path):
        backup_name = f"backup_{datetime.now().strftime('%Y-%m-%d')}.zip"
        zip_path = os.path.join("/tmp", backup_name)
        shutil.make_archive(zip_path.replace(".zip", ""), "zip", folder_path)
        return zip_path
    else:
        return f"No folder in {folder_path}"


async def send_to_saved_messages(zip_path):
    """Handles sending file into Saved Messages."""
    async with TelegramClient("Session", API_ID, API_HASH) as client:
        await client.send_file(InputPeerSelf(), zip_path, caption="Monthly backup")
        print(f"Backup sent to Saved Messages: {zip_path}")

        try:
            os.remove(zip_path)
            print("Temp file removed from /tmp")
        except Exception as e:
            print(f"Failed to delete file: {e}")


async def main():
    # calles function and stores path of .zip file
    zip_path = zip_folder(FOLDER_PATH)
    await send_to_saved_messages(zip_path)


if __name__ == "__main__":
    asyncio.run(main())
