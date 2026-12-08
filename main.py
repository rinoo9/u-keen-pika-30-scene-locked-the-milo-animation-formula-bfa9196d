#!/usr/bin/env python3
"""Generate the round-2 Milo animation formula entry (pure stdlib)."""

import os

ENTRY = """MILO FORMULA v2 — 'Milo the Orange Cat and the Rain Lantern'

SCENE LOCK (paste in every scene prompt): Milo, orange tabby, white chest patch, green eyes, pink nose, torn left ear, red scarf; seed 42, same still, same model. Camera: 2.35:1, 24fps, slow push-in, 5s per scene, eye-level, Milo frame-left. Never change coat, eyes, scarf, or framing.

VISUAL LOCK: cold blue rain vs warm amber lantern glow; soft depth of field, grain 5%, light vignette; palette night #0E1B2E, amber #FFB347; rain -18dB loop, thunder every 20s, lantern hum 220Hz under glow shots, no music until scene 4.

TOOLCHAIN: Runway Gen-4 or Pika 2.2, image-to-video, motion 3/10, upscale 1080p, grade shadows +8, warm highlights.

SCENES: 1) Rainy street, Milo under awning, lantern dark. 2) Milo pads to lantern, paw touches glass, nothing happens — beat. 3) Lantern ignites, amber spreads, rain turns gold, Milo's eyes widen. 4) Milo sits in the glow, scarf lifts, camera pulls back, whole street lights on, one piano note."""


def main():
    # Round 2 tightens the lock: same cat, same design, same framing in
    # every scene, with a sharper beat (the failed touch) and a payoff
    # where the whole street lights up, not just the lantern.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    assert 1 <= len(ENTRY) <= 1000, "entry length %d out of range" % len(ENTRY)


if __name__ == "__main__":
    main()
