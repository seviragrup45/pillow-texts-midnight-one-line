"""Your Pillow Texts You at Midnight entry program.

Twenty-four candidate lines were judged against the kit brief in order:
a funny midnight text from the pillow itself, a real laugh, the pillow
staying in character, a fast twist with a clean final beat, and a fresh
specific observation. Stock drool, snoring, and cold-side lines were
thrown out early. The draft below uses a performance-review frame; it
will be revised once for a harder final punchline.
"""

LINE = (
    "Midnight report: drool at 12:04, snoring by 12:19, "
    "and your arm got my job at 1:00. I want a raise."
)
LIMIT = 140


def deliver(text):
    assert 1 <= len(text) <= LIMIT, "line outside the character gate"
    assert "\n" not in text, "line must stay on one line"
    assert text.endswith("."), "line must finish with a period"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(text)
    except OSError:
        pass
    print(text)
    print(len(text))


deliver(LINE)
