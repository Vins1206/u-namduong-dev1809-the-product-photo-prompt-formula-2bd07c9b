"""Write one reusable product-photo prompt formula to /output/entry.txt.

Candidates drafted in-session (template + filled example, <120 words):
1. Hero softbox: centered three-quarter view, 85mm f/8, softbox
   upper-left, bounce fill, rim light, seamless matte backdrop,
   soft shadow, no hands/props/overlays/reflections. Example: mug.
2. Flat-lay: top-down 50mm, window light, linen surface, props
   around the product. Pretty, but props fight small products and
   top-down hides labels, so it is not universal.
3. Dramatic dark: black backdrop, hard side light, deep shadow,
   luxury mood. Striking for perfume, wrong for soap or snacks.
4. Lifestyle hand-held: hand holding product by a sunny window,
   shallow depth of field. Human scale, but hands and blur break
   clean e-commerce listing rules.
5. Floating splash: product levitating with water droplets and
   motion. Eye-catching ad shot, hard to reuse and often fake.

Winner: candidate 1. It locks every photography decision (angle,
lens, lighting, background, style) into fixed slots and leaves
only [PRODUCT] and [COLOR] to swap, so any small product gets the
same studio listing shot; the filled mug example proves the swap.
"""

import os

ENTRY = (
    'FORMULA: Swap [PRODUCT] and [COLOR] only: "Studio e-commerce '
    "photo of [PRODUCT], centered, fills 80% of frame, three-quarter "
    "view slightly above, 85mm lens at f/8, tack-sharp; large "
    "softbox upper-left, white bounce fill right, subtle rim light; "
    "seamless matte [COLOR] backdrop/surface, soft shadow beneath; "
    "true colors, label facing camera, clean premium style, "
    "ultra-detailed; no hands, props, "
    'overlays, or reflections."\n'
    'EXAMPLE: "Studio e-commerce photo of a matte sage speckled '
    "ceramic mug, centered, fills 80% of frame, three-quarter view "
    "slightly above, 85mm lens at f/8, tack-sharp; large softbox "
    "upper-left, white bounce fill right, subtle rim light; "
    "seamless matte cream backdrop/surface, soft shadow beneath; "
    "true colors, label facing camera, clean premium style, "
    "ultra-detailed; no hands, props, "
    'overlays, or reflections."'
)


def main() -> None:
    words = len(ENTRY.split())
    assert words < 120, words
    assert "[PRODUCT]" in ENTRY and "[COLOR]" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
