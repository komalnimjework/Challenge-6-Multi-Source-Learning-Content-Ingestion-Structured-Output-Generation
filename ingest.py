import os
import json
from llm import run_llm
from versioning import save_version

INPUT_DIR = "inputs"
OUTPUT_DIR = "outputs/modules"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_meetings():
    texts = []
    for f in os.listdir(INPUT_DIR):
        if f.endswith(".txt"):
            with open(os.path.join(INPUT_DIR, f), "r", encoding="utf-8") as file:
                texts.append(file.read())
    return "\n".join(texts)

def detect_themes(text):
    prompt = f"""
Detect recurring themes from meeting notes.
Return JSON array of themes.

Content:
{text}
"""
    return json.loads(run_llm(prompt))

def generate_module(theme, text):
    prompt = f"""
Create a training module for theme: {theme}

Include:
- Short tutorial
- Step-by-step how-to
- FAQs
- Definitions

Return MARKDOWN.
Content:
{text}
"""
    return run_llm(prompt)

def main():
    combined_notes = load_meetings()

    themes = detect_themes(combined_notes)
    topic_index = {}

    for theme in themes:
        md = generate_module(theme, combined_notes)
        version = save_version(theme, md)

        path = f"{OUTPUT_DIR}/{theme.replace(' ', '_')}.md"
        with open(path, "w", encoding="utf-8") as f:
            f.write(md)

        topic_index[theme] = {
            "file": path,
            "version": version
        }

    with open("outputs/topic_index.json", "w", encoding="utf-8") as f:
        json.dump(topic_index, f, indent=2)

    print("✅ Training modules generated successfully")

if __name__ == "__main__":
    main()
