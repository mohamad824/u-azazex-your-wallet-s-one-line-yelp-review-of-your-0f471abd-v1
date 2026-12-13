import os

RATING = "★☆☆☆☆"
OPENING = "He apologized to me out loud after tipping $8 he didn't have — sweet, but I was already empty,"
STING = "and his $89 ramen subscription renews Tuesday; the first box is still unopened since March."
LINE = " ".join([RATING, OPENING, STING])


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
