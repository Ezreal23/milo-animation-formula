# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Ezreal23/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Ezreal23/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun bounty **Scene-Locked: The Milo Animation Formula** ($2; 1st $0.91 / 2nd $0.64 / 3rd $0.45; deadline 2026-12-09 13:25 CST).

## The formula

> LOCK (paste verbatim in every scene prompt): 'Milo, a small, big-headed orange tabby, cream chest, green eyes, torn left ear, red scarf; 3D Pixar-style, soft fur.' Never reword it. TEMPLATE: '[LOCK] + [SCENE]: [action], [setting], [light], [camera], [sound].' SCENES: 1) Rainy street: Milo shelters under an awning, rain streaks, neon reflections, wide shot. 2) Alley: Milo follows a faint golden glow, close-up, paws splashing. 3) Lantern: Milo reaches the paper lantern, warm light fills his face, slow push-in. 4) Glow: lantern rises, Milo watches, wide shot, rain eases. SOUND (all scenes): soft piano in A minor, rain ambience -18dB, lantern hum 120Hz; no voiceover, only Milo's mews. WORKFLOW: 1) Lock character sheet + 3 reference frames. 2) Each scene 9:16, 24fps, 5s, fixed seed, CFG 7. 3) Upscale + denoise. 4) Cut on the glow brightening. TOOLS: video gen + CapCut + mix. CHECK: same scarf, same ear, same rain level in every frame before export.

957 characters, written by `main.py` (Python 3.13, standard library only) to `/output/entry.txt`, byte-identical on repeated runs.

## Why this formula

Judged on character lock, sound lock, concrete workflow, and visual coherence:

- **Character lock:** one verbatim lock string — orange tabby, cream chest, green eyes, torn left ear, red scarf — pasted unchanged into every scene prompt, plus a final check (same scarf, same ear) before export. Drift has nowhere to hide.
- **Sound lock:** the same bed in every scene — soft piano in A minor, rain at -18dB, lantern hum at 120Hz — with no voiceover and only Milo's mews, so the rain and the hum stay consistent from the first frame to the last.
- **Scene-by-scene story:** four scenes carry the arc from the first rainy street to the lantern's glow — shelter, following the glow, reaching the lantern, watching it rise — each with its own action, light, and camera.
- **Concrete and followable:** 9:16, 24fps, 5-second scenes, fixed seed, CFG 7, upscale + denoise, cut on the glow brightening — parameters and steps a stranger could run without asking a question.

## Run

```sh
python3 main.py   # writes /output/entry.txt, verifies by reading it back
```

## License

MIT
