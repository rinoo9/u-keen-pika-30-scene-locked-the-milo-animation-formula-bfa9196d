#!/usr/bin/env python3
"""Writes the Milo Animation Formula entry to /output/entry.txt.

Pure Python 3 standard library, no network access. Fully deterministic:
the same bytes are written on every run. The entry is 977 characters,
inside the 1-1000 character gate.
"""

import os

ENTRY = """MILO FORMULA — 'Milo the Orange Cat and the Rain Lantern'

CHARACTER LOCK (paste in every scene): Milo, small orange tabby, white chest patch, green eyes, pink nose, torn left ear, red scarf. Seed 42, same reference still, same model every scene. Never change coat, eyes, scarf.

VISUAL LOCK: cold blue rain vs warm amber lantern glow; 2.35:1, 24fps, soft depth of field, grain 5%, light vignette. Palette: night #0E1B2E, amber #FFB347.

SOUND LOCK: rain loop -18dB throughout; thunder every 20s; lantern hum 220Hz under glow shots; no music until the final scene, then one piano note.

TOOLCHAIN: Runway Gen-4 or Pika 2.2, image-to-video, motion 3/10, slow push-in, 5s per scene, upscale 1080p, DaVinci grade: shadows +8, warm highlights.

SCENES: 1) Rainy street, Milo under awning, lantern dark. 2) Milo pads to lantern, paw touches glass. 3) Lantern ignites, amber light spreads, rain turns gold. 4) Milo sits in the glow, scarf lifts, camera pulls back, street lights on.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
