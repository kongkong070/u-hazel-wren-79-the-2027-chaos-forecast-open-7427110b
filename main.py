"""Write the 2027 chaos forecast line to /output/entry.txt."""

import os

FORECAST = (
    "In 2027 the crisis queues at 6 a.m.: ATMs cap cash at $40, "
    "eggs hit $11 a dozen, and pawnshops weigh wedding rings like scrap."
)


def validate(text: str) -> str:
    """Enforce the gate: one non-blank line of 1 to 140 characters."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("forecast must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("forecast must be a single line")
    if len(cleaned) > 140:
        raise ValueError(f"forecast is {len(cleaned)} chars, over the 140 cap")
    return cleaned


def output_dir() -> str:
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    # Clear only children; /output may be a bind mount and must not be removed.
    for name in os.listdir(target):
        path = os.path.join(target, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate(FORECAST) + "\n")


if __name__ == "__main__":
    main()
