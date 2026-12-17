"""The Pillow's Alibi: one funny line, spoken by the pillow itself.

Design: the pillow does not deny anything. It presents a ledger -- six
years of being drooled on, rebranded by the owner as "rest" -- and then
reclassifies the stolen morning as wages owed. The grudge is specific,
the logic is airtight in pillow law, and the twist ("back pay") lands
as the final two words.
"""

import os

GRIEVANCE = "Six years you've drooled on me and called it rest."
VERDICT = "I took one morning back: that's not lateness, that's back pay."

LIMIT = 160


def alibi() -> str:
    """Join the grievance to the verdict and hold the 160-character cap."""
    line = GRIEVANCE + " " + VERDICT
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"alibi is {len(line)} characters, cap is {LIMIT}")
    if "\n" in line:
        raise ValueError("alibi must stay on one line")
    if not line.startswith("Six years") or "back pay" not in line:
        raise ValueError("the pillow must plead its own case, twist last")
    return line


def output_path() -> str:
    """Where the grader wants the text, with a beside-the-script fallback."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> None:
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(alibi() + "\n")


if __name__ == "__main__":
    main()
