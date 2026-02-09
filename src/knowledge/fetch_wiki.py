import wikipedia
import os

wikipedia.set_lang("en")
TOPICS = [
    "Anemia",
    "Leukopenia",
    "Thrombocytopenia",
    "Hemoglobin",
    "Platelet",
    "White blood cell",
    "Complete blood count",
]

SAVE_DIR = "src/knowledge"
os.makedirs(SAVE_DIR, exist_ok=True)


for topic in TOPICS:
    try:
        print(f"Fetching: {topic}")

        page = wikipedia.page(topic, auto_suggest=False)

        content = page.content

        filename = topic.replace(" ", "_") + ".txt"

        with open(f"{SAVE_DIR}/{filename}", "w", encoding="utf-8") as f:
            f.write(content)

        print("Saved ✓")

    # 🔥 handle ambiguity automatically
    except wikipedia.exceptions.DisambiguationError as e:
        print(f"Disambiguation for {topic}")

        best = e.options[0]  # pick first suggestion
        print("Using:", best)

        page = wikipedia.page(best)
        content = page.content

        filename = best.replace(" ", "_") + ".txt"

        with open(f"{SAVE_DIR}/{filename}", "w", encoding="utf-8") as f:
            f.write(content)

        print("Saved ✓")

    except Exception as ex:
        print("Skipped:", topic, ex)
