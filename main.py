"""Write the revised one-line restart popup to /output/entry.txt.

The line is a brutally honest 'Restart Required to Install Updates' popup:
it interrupts a resignation letter at 90% and removes the choice entirely.
"""

import os

LINE = "Restart required to install updates. Your resignation letter was 90% finished. There is no button for 'after I send it.' Restarting in 10 seconds. [Restart now]"


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
