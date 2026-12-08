#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt.
"""
import os

FORMULA = (
    "LOCK (paste verbatim in every scene prompt): 'Milo, a small, big-headed orange tabby, cream chest, green eyes, torn left ear, red scarf; 3D Pixar-style, soft fur.' Never reword it. TEMPLATE: '[LOCK] + [SCENE]: [action], [setting], [light], [camera], [sound].' SCENES: 1) Rainy street: Milo shelters under an awning, rain streaks, neon reflections, wide shot. 2) Alley: Milo follows a faint golden glow, close-up, paws splashing. 3) Lantern: Milo reaches the paper lantern, warm light fills his face, slow push-in. 4) Glow: lantern rises, Milo watches, wide shot, rain eases. SOUND (all scenes): soft piano in A minor, rain ambience -18dB, lantern hum 120Hz; no voiceover, only Milo's mews. WORKFLOW: 1) Lock character sheet + 3 reference frames. 2) Each scene 9:16, 24fps, 5s, fixed seed, CFG 7. 3) Upscale + denoise. 4) Cut on the glow brightening. TOOLS: video gen + CapCut + mix. CHECK: same scarf, same ear, same rain level in every frame before export."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    # Read back and verify: the file must hold exactly the formula.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == FORMULA, "entry.txt does not match the formula"
    assert 1 <= len(written) <= 1000, "entry.txt outside the 1-1000 char gate"


if __name__ == "__main__":
    main()
