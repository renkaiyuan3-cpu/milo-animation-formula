"""Scene-Locked: The Milo Animation Formula — make.fun entry.

Writes the animation formula to /output/entry.txt (gate: 1-1000 UTF-8 chars).
Run: python3 main.py
"""

import os

ENTRY = """MILO FORMULA — Scene-Locked Animation Bible
LOCK (paste verbatim into every prompt): "Milo, small orange tabby kitten, amber eyes, cream belly, red collar with brass bell; soft cel-shaded 3D, warm amber/teal palette, 35mm lens, Kodak 2383 LUT +8 warmth, seed 7."
TEMPLATE: "[LOCK] [ACTION], rainy old-town street at dusk, wet cobblestones, glowing paper lanterns, [CAMERA], rain steady, lantern hum 220Hz, erhu+piano 60bpm."
WORKFLOW: 1) 6-scene storyboard 2) stills first (image gen, --style raw) 3) image-to-video 5s/scene (Kling 2.1, CFG 0.6, motion 4) 4) Topaz 4K upscale 5) DaVinci grade+mix, loudness -16 LUFS.
SCENES: 1) Milo shelters under eave, rain, wide shot 2) notices lantern, slow push-in 3) paws at lantern, close-up, hum rises 4) lantern lights, warm glow on fur 5) Milo carries lantern home, tracking shot 6) window glow, bell chimes, fade.
AUDIO LOCK: rain -18dB every scene; hum only under lantern shots; no dialogue; same music bed throughout. NEG: no extra limbs, no text."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
