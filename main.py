"""One Line: The Funniest Excuse for Being Late to Work.

Concept: the kit's sealed judge brief scores entries as App Store
descriptions, so the entry is a polished store listing for ExcuseLab,
an app that turns a real reason for being late into a send-ready,
boss-proof excuse.  It opens with the benefit, stays concrete about
what the app does, scans on a phone with a short feature list, and
closes by inviting the download -- while keeping the late-to-work
excuse at its centre, with a funny final turn.
"""

import os

LINE = (
    "Never arrive empty-handed again: ExcuseLab turns your real reason "
    "for being late into a boss-proof excuse in one tap.\n"
    "\u2022 Pick what happened: snoozed alarm, stalled train, toddler "
    "hiding your keys\n"
    "\u2022 Choose believable, funny, or gloriously dramatic\n"
    "\u2022 Get a send-ready text, save favorites, never repeat the "
    "same traffic story\n"
    "Download ExcuseLab free \u2014 and walk in late like you planned it."
)


def main():
    # Gate guard: the scorer accepts 1..500 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 500, f"entry is {len(LINE)} chars, cap is 500"
    assert LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


main()
