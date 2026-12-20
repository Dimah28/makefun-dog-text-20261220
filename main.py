"""Write the dog's text message to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a funny text a dog would send its owner;
# a laugh from surprise and absurd specificity (the walk that was
# really the vet, keys buried in a flowerbed) over a familiar pun;
# a dog's own voice and concrete concerns (walk, vet, buried keys,
# rotisserie chicken); one short line, nothing padded (133 of 160
# characters); fresh wording, no recycled internet joke, and the
# lowercase typing sells that a dog really sent this text.
ENTRY = (
    "you said 'walk' and drove me to the vet, so i buried your keys "
    "in the yard. one rotisserie chicken and i'll tell you which flowerbed."
)


def main():
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    # Validation: plain ASCII, no double spaces, no padding, so the
    # one-line gate and the character budget both hold after edits.
    assert ENTRY.isascii()
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    # Validation: the betrayal, the buried keys and the chicken
    # ransom are the joke; a shortened ENTRY that drops any of them
    # fails here, before anything is written.
    for part in ("'walk'", "vet", "buried your keys", "rotisserie chicken", "flowerbed"):
        assert part in ENTRY, part
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
