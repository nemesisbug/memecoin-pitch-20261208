"""One-line memecoin pitch: writes the pitch to /output/entry.txt."""
import os

ENTRY = (
    "$GROUPCHAT: backed by 47 unread messages, zero fundamentals, and one "
    "friend who keeps typing 'trust me bro' until the chart believes him too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
