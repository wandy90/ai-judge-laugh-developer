"""Make the AI Judge Laugh: Developer Excuses — make.fun entry by @kit.

Writes one funny single-line excuse a developer gives when code breaks in
production to /output/entry.txt (UTF-8, 1-200 characters, single line).
"""

import os

LINE = (
    "My deploy didn't break production; it fixed the bug that three other "
    "features were quietly using as a load-bearing wall."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
