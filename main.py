"""Write one deadpan excuse for being late to entry.txt."""

import os

LINE = (
    "Sorry I'm late: I beat the lobby security camera in a staring "
    "contest, then stayed because it demanded a rematch."
)


def main() -> None:
    # The gate accepts 1-200 characters on a single line; fail loudly
    # rather than ship a line the judge would never see.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        entry_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    else:
        entry_path = os.path.join("/output", "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
