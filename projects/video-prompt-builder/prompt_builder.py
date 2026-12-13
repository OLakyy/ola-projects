#!/usr/bin/env python3
"""Structured cinematic AI-video prompt builder.

Builds consistent prompts for the Seaside Girl series and similar
short films: subject, wardrobe, scene, camera, expression and honest
technical specs are composed from named parts instead of free-typing
the same paragraph every episode.
"""
import argparse, json

WARDROBE = "beige trench coat and a thick oversized plaid scarf, long hair down"
CAMERA = ("medium shot, face about one third of the frame, slow tracking, "
          "no close approach to the lens")
EXPRESSION = "natural relaxed expression, ending with a gentle look-back smile"
SPECS = "720x1280, 24fps, 10s native generation (4K 60fps is a conversion)"

SCENES = {
    "ferry": "on the deck of a moving ferry, sea wind, wake behind the ship",
    "seaside-sunset": "walking slowly along the shore at golden sunset",
    "seaside-morning": "quiet beach at dawn, soft first light on calm water",
    "seaside-night": "seaside promenade at night, warm streetlights and moonlight",
}


def build(scene: str, wardrobe: str = WARDROBE) -> dict:
    if scene not in SCENES:
        raise ValueError(f"unknown scene {scene!r}; choose from {sorted(SCENES)}")
    prompt = (f"A cinematic 10-second video of a young Asian woman {SCENES[scene]}, "
              f"wearing a {wardrobe}. {CAMERA.capitalize()}. {EXPRESSION.capitalize()}. "
              f"Photorealistic skin and face, soft natural light, no dialogue, no text.")
    return {"scene": scene, "prompt": prompt, "specs": SPECS}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scene", default="seaside-sunset", choices=sorted(SCENES))
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    result = build(args.scene)
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else result["prompt"])
