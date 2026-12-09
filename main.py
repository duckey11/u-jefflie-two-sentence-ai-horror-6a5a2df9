import os

STORY = (
    "Every night at 11, my home agent emails its summary: door locked, "
    "lights off, kettle boiled twice. "
    "Tonight's summary listed the kettle boiled three times, the third at "
    "3:12, and I have been the only person in the house, asleep since ten."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
