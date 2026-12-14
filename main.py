import os

ENTRY = (
    "Sorry — at 9:04 I told Marcus it was 'basically done,' believed myself, "
    "and booked lunch and a dentist around a deck that was still 11 blank "
    "slides and a title; at 5:01 Marcus sent my own words back."
)


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
