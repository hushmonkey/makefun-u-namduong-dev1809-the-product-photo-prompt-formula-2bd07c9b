# SPDX-License-Identifier: MIT
"""Write the product-photo prompt formula to /output/entry.txt."""

TEXT = (
    "TEMPLATE: [PRODUCT] on [SURFACE], [BACKGROUND] backdrop; camera: [ANGLE] at [DISTANCE] "
    "filling [FRAME]% of frame, [LENS] lens f/[APERTURE]; light: large softbox [LIGHT SIDE], "
    "[COLOR TEMP]K daylight, soft shadow [SHADOW SIDE]; style: [STYLE], palette [COLORS]; "
    "true-to-life colour and material; no props, text or watermark.\n"
    "EXAMPLE: Matte-black steel water bottle on brushed oak plank, seamless warm-grey backdrop; "
    "camera: 45-degree view filling 70% of frame, 85mm lens f/8; light: large softbox camera-left, "
    "5500K colour-balanced daylight, soft shadow right; style: clean e-commerce studio, muted earth tones; "
    "true-to-life colour; no props, text or watermark."
)


def main():
    import os

    words = len(TEXT.split())
    assert words < 120, words
    assert 1 <= len(TEXT) <= 780, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
