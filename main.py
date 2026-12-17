import os

ENTRY = (
    "Auto-reply: my human is on vacation and took the only opposable thumbs "
    "in the house, so I can't open your email, the treat jar, or the door "
    "I've been yowling at for an hour."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
