"""Milo Animation Formula v3 — entry generator (pure stdlib, deterministic).

Writes the Scene-Locked Milo formula entry to /output/entry.txt.
"""

import os

ENTRY = """MILO FORMULA v3 — 'Milo the Orange Cat and the Rain Lantern'

HOOK (first 3s): dark lantern + 'One cat. One dark lantern.' Open every scene on it.

LOCK (paste every scene): Milo, orange tabby, white chest, green eyes, pink nose, torn left ear, red scarf; seed 42, same still. 2.35:1, 24fps, slow push-in, 5s/scene, Milo frame-left.

LOOK: cold blue rain vs warm amber glow; grain 5%, vignette; night #0E1B2E, amber #FFB347.

SOUND: rain -18dB loop, thunder every 20s, lantern hum 220Hz under glow, no music until scene 4.

TOOLS: Runway Gen-4 or Pika 2.2, image-to-video, motion 3/10, 1080p, shadows +8, warm highlights.

SCENES + CAPTIONS: 1) Rainy street, Milo under awning, lantern dark — 'He waited for the light.' 2) Paw touches glass, nothing — 'It stayed dark.' 3) Paw presses again, flicker, dies, ignites; rain turns gold, eyes widen — 'Then it listened.' 4) Milo in the glow, scarf lifts, pull back, street lights on, one piano note — end: 'Some lights wait for the right paw.'"""


def main():
    # Gate: entry must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000, "entry length %d outside 1..1000" % len(ENTRY)
    # Caption rule: every scene carries exactly one caption line, plus an end card.
    assert ENTRY.count("— '") == 4, "expected 4 scene captions"
    assert ENTRY.count("end: '") == 1, "expected 1 end-card line"
    # Hook device: the repeatable opening line must appear exactly once,
    # in the HOOK section, so every scene can open on the same dark lantern.
    assert ENTRY.count("One cat. One dark lantern.") == 1, "hook line missing or duplicated"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
