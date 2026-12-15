"""Product photo prompt formula, one reusable entry text.

Deterministic, standard library only. Writes the formula plus
filled example to /output/entry.txt, or to the path argument.
"""

import os
import sys

ENTRY_TEXT = """FORMULA (swap only [PRODUCT]): Studio e-commerce photo of [PRODUCT: name+color+material+size], one item centered, fills 80% of 1:1 2048px frame, label facing camera. BG: seamless white #FFFFFF sweep, soft contact shadow. LIGHT: 5500K softbox 45° left-above, reflector right, no harsh glare. ANGLE: 3/4 view at lens height. LENS: 85mm, f/8, ISO100, sharp front-to-back. STYLE: clean catalog, true color, no props. NEGATIVE: hands, extra parts, warped logo/text, blur, reflections, watermark. CHECK vs reference: label legible, color matches swatch, part count and proportions exact; any fail = re-roll same prompt, change only failed slot.
EXAMPLE: matte-black 350ml steel bottle, cap on, white sweep, softbox left, 3/4 at 85mm f/8, "TRAIL" label readable, cap+body only."""


def main():
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) < 120, len(text.split())
    assert text.strip(), "entry must not be only whitespace"
    assert "[PRODUCT" in text, "formula must keep its product slot"
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
