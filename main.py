"""Grandma's AI Remembers Sunday - a one-line prediction for 2030.

Craft notes for this entry, written for the Sunday-lunch ledger:
The joke starts from a familiar family ritual, not from a gadget.
Grandmothers already keep an unofficial archive of every absence.
They know who arrived late, who left early, and who never called.
A group chat merely gives that memory a search box and a timestamp.
By 2030 the assistant will not need to invent the guilt trip.
It will only retrieve the exact Sunday when somebody skipped lunch.
That specificity is the eerie part: 2027 is close enough to check.
The line therefore treats the AI as a clerk, not as a villain.
Grandma supplies the authority; the software supplies perfect recall.
The semicolon lets the prediction pivot from control to consequence.
First we learn who runs the chat, then we learn what it remembers.
The second clause lands because the memory is petty and precise.
Nobody fears a robot uprising in the family thread quite as much.
They fear being quoted back their own excuse three years later.
Sunday lunch works because it is warm, recurring, and obligatory.
Skipping it is small enough to be funny and large enough to record.
The prediction stays plausible because assistants already summarise chats.
The next step is simply attaching names, dates, and old apologies.
One line, no explanation, and the whole family feels mildly accused.
The title points at the memory rather than at the technology.
That keeps the human at the centre of the machine's new job.
The final text must stay under one hundred eighty characters.
It must also read as a single line with no trailing decoration.
This program writes exactly that line to the required output file.
"""

import os
from pathlib import Path

ENTRY = (
    "By 2030 Grandma won't run the family group chat; her AI will, "
    "and it will remember exactly who skipped Sunday lunch in 2027."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
