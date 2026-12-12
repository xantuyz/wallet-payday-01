import os
import sys

WALLET_LINE = (
    "I didn't lose your paycheck. I watched rent, a $38.50 Steam sale, "
    "and your cousin's wedding envelope divide it like an inheritance. "
    "I inherited the receipts."
)


def chosen_folder():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def guard_line(text):
    if not text.strip():
        raise ValueError("wallet line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("wallet line must stay on one line")
    if len(text) > 200:
        raise ValueError("wallet line exceeds 200 characters")


def main():
    guard_line(WALLET_LINE)
    folder = chosen_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = WALLET_LINE.encode("utf-8")
    handle = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(handle, 0o644)
        os.write(handle, payload)
    finally:
        os.close(handle)
    with open(target, "rb") as saved:
        if saved.read() != payload:
            raise ValueError("saved entry does not match the wallet line")


if __name__ == "__main__":
    main()
