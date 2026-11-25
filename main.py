"""Museum of the Year 3000 — one-line museum label entry.

Writes a single deadpan museum label, as a museum in the year 3000 would
place it beside an ordinary object from today, to entry.txt.
Deterministic: no network, no randomness, no clock, same bytes every run.
"""

import os

# The label: a plastic fork, misread by future archaeologists.
LABEL = (
    "Plastic Fork (c. 2024). A single-use eating tool. "
    "Archaeologists have dug up more of these than human skeletons."
)


def main() -> None:
    text = LABEL.strip()
    assert text, "label must not be empty or whitespace only"
    assert len(text) <= 200, "label exceeds the 200-character gate"
    assert "\n" not in text, "label must stay a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
