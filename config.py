# config.py
import os

# Токен бота
import os
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Путь к файлу медитации.
# Варианты:
# 1) Использовать локальный файл в проекте: media/meditation.mp3
#    Тогда положи файл в <project_root>/media/meditation.mp3
# 2) Или использовать уже загруженный в эту сессию путь: /mnt/data/Медитация 2.mp3
#
# По умолчанию — сначала пытаемся относительный файл в проекте, если нет — используем путь из сессии.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REL_MEDIA_PATH = os.path.join(BASE_DIR, "media", "meditation.mp3")
UPLOADED_PATH = "/mnt/data/Медитация 2.mp3"

# Конечный путь к аудио — flows.py будет использовать это значение (проверка наличия файла).
AUDIO_FILE_PATH = REL_MEDIA_PATH if os.path.exists(REL_MEDIA_PATH) else UPLOADED_PATH

# Путь к файлу истории (будет внутри utils)
CHAT_HISTORY_PATH = os.path.join(BASE_DIR, "utils", "chat_history.jsonl")
