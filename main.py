import os

# Umbrella broke in the rain: one sentence, its funniest excuse
EXCUSE = "My umbrella did not break; it resigned mid-storm because you bought me for less than a coffee, held me one-handed in a gale, and expected loyalty."


def main():
    print(EXCUSE)
    out = os.environ.get("MAKEFUN_OUTPUT") or "/output"
    path = out if out.endswith(".txt") else os.path.join(out, "entry.txt")
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")
    except OSError:
        with open(os.path.join(os.getcwd(), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
