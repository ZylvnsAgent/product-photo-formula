"""The Product Photo Prompt Formula — make.fun entry.

Writes one reusable fill-in prompt formula plus one filled example
(109 words, under the 120-word gate) to /output/entry.txt.
Structure: locked photographic slots, negative constraints plus an
export check, then a filled example a seller can copy.
Deterministic, no network, no input needed.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    'My formula: "Studio e-commerce photo of [PRODUCT: material + color + '
    'finish], centered on [BACKGROUND: warm ivory seamless / pale stone], '
    '[ANGLE: 45° three-quarter / straight-on], shot on 85mm lens at f/8, '
    'large softbox upper-left, gentle fill right, soft contact shadow, '
    'product fills 70% of a square 1:1 frame, label razor-sharp, '
    'true-to-life color, one [PROP] placed behind, never covering the '
    'product. No text, hands, logos, warped labels, extra items, harsh '
    'reflections." Swap only brackets; keep lens, light, crop fixed across '
    'listings. Export sRGB, 2048×2048, 8% breathing room. Example: matte '
    'sage ceramic mug with cream interior on pale stone, 45° view, linen '
    'napkin behind, soft morning light, crisp glaze detail.'
)


def main():
    words = len(ENTRY.split())
    assert 102 <= words <= 117, f"entry must sit near the 120-word gate, got {words}"
    for slot in ("[PRODUCT", "[BACKGROUND", "[ANGLE", "[PROP]"):
        assert slot in ENTRY, f"missing fill-in slot {slot}"
    assert "Example:" in ENTRY, "brief requires one filled example"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    out = OUTPUT_PATH
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as fh:
        assert fh.read().strip() == ENTRY, "written entry does not match ENTRY"


if __name__ == "__main__":
    main()
