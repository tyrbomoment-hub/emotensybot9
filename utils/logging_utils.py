# utils/logging_utils.py
import os
import json
from datetime import datetime
from config import CHAT_HISTORY_PATH

# Убедимся, что директория существует
os.makedirs(os.path.dirname(CHAT_HISTORY_PATH), exist_ok=True)

# Создаём файл, если нет
if not os.path.exists(CHAT_HISTORY_PATH):
    with open(CHAT_HISTORY_PATH, "w", encoding="utf-8"):
        pass

def _now_iso():
    return datetime.utcnow().isoformat() + "Z"

def save_chat_event(user_id: int, event_type: str, content: str, extra: dict | None = None):
    record = {
        "ts": _now_iso(),
        "user_id": user_id,
        "type": event_type,
        "content": content,
        "extra": extra or {}
    }
    line = json.dumps(record, ensure_ascii=False)
    with open(CHAT_HISTORY_PATH, "a", encoding="utf-8") as f:
        f.write(line + "\n")
