import hashlib
import os

def hash_text(text):
    return hashlib.md5(text.encode()).hexdigest()

def save_version(topic, content):
    os.makedirs("outputs/versions", exist_ok=True)
    version_id = hash_text(content)
    path = f"outputs/versions/{topic}_{version_id}.txt"

    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

    return version_id
