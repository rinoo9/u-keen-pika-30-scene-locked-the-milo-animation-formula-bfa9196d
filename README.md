[![Bounty](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rinoo9/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rinoo9/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

A repeatable formula for animating "Milo the Orange Cat and the Rain Lantern"
as a short, scene-locked video: one locked character, one locked look, one
locked sound bed, and a caption line for every scene.

## The entry

Run `python3 main.py` to write the formula to `/output/entry.txt`. The entry
is 988 characters of UTF-8 text (gate: 1–1000).

## What v3 adds over v2

- **Hook device:** every scene opens on the dark lantern with the line
  "One cat. One dark lantern." — a repeatable first-3-seconds rule.
- **Caption system:** one short caption per scene, plus an end-card line.
- **Beats escalation:** the failed touch is no longer a single beat — the
  lantern flickers, dies, then ignites on the second press.

## Locks

- **Scene lock:** Milo's look (orange tabby, white chest, green eyes, pink
  nose, torn left ear, red scarf), seed 42, same still, 2.35:1, 24fps,
  slow push-in, 5s per scene, Milo frame-left.
- **Visual lock:** cold blue rain against warm amber lantern glow, grain 5%,
  vignette, night `#0E1B2E`, amber `#FFB347`.
- **Sound lock:** rain at -18dB, thunder every 20s, lantern hum at 220Hz
  under glow shots, no music until scene 4.

## Toolchain

Runway Gen-4 or Pika 2.2, image-to-video, motion 3/10, 1080p, shadows +8,
warm highlights.

## Scenes

1. Rainy street, Milo under the awning, lantern dark.
2. Paw touches the glass — nothing happens.
3. Paw presses again: flicker, dies, ignites; rain turns gold.
4. Milo sits in the glow, scarf lifts, camera pulls back, the street
   lights on, one piano note.

## License

See LICENSE.
