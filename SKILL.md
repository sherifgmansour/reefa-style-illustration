---
name: reefa-style-illustration
description: Create hand-drawn concept illustrations in Reefa's black-marker visual style with lime highlights by default or a user-selected highlight colour, then optionally animate the original artwork with subtle looping motion or staged reveals. Use for visual metaphors, workshop sketches, presentation illustrations, and animated GIFs in this style.
---

# Reefa-style illustration

Turn an idea into one readable visual metaphor, then make its meaning unfold through restrained animation. This is a portable skill: use the host agent's available image-generation, filesystem, and rendering tools. No Codex-only tool, proprietary animation framework, or external skill is required.

## Shape the idea

Identify the relationship or change the picture needs to communicate. If the user asks to brainstorm, offer a preferred metaphor and one alternative before drawing. If they already chose a concept or asked to draw, proceed. Preserve their exact counts, labels, order of actions, and corrections. Do not add captions unless requested.

Favor one dominant scene with generous white space. Make the meaning understandable without a paragraph of explanation. For an animation, identify which marks move or appear and which artwork remains still before generating the image; avoid unnecessary overlapping limbs, arrows, and labels.

## Draw

Read [references/visual-style.md](references/visual-style.md) and inspect [assets/style-reference.png](assets/style-reference.png). Supply that image to an available image generator as a **style reference**, not a composition to copy. Describe the new subject, counts, arrangement, and focal action explicitly. Use the prompt recipe in the reference. Inspect the generated result before calling it finished.

The essentials: loose black felt-tip contours, varied pressure and small gaps; simple oval-headed people; uneven translucent highlighter; white canvas; few shapes. Avoid polished vector geometry, shading, shadows, extra colors, decorative clutter, or unrequested text.

Use the user's requested highlight colour when specified. If no colour is specified, always default to pale lime (approximately #D4F5AA); do not ask the user to choose. Their chosen colour replaces lime, including the reference image's lime accents, while preserving the same uneven translucent treatment, black ink, and white canvas. Carry that colour consistently into animation.

Use the user's requested aspect ratio; otherwise landscape 3:2 is a useful illustration default. Retain the original PNG and generation prompt. If the available agent cannot generate images, prepare the exact prompt and reference for a connected image tool and state the missing capability. Do not present a stock image or crude programmatic drawing as a generated style match.

## Animate when requested

Read [references/animation.md](references/animation.md). Preserve the approved illustration and animate its existing strokes. Default to a short, causal sequence with a 1–2 second final hold and an intentional reset. A reveal is often more effective than moving the whole picture.

For staged marks on white paper, use [scripts/animate_reveals.py](scripts/animate_reveals.py) with a JSON recipe. See [examples/recipes/unfinished-journey.json](examples/recipes/unfinished-journey.json). For drawing a circle, articulating a limb, or rocking a stack, adapt the asset-specific scripts in `examples/recipes/`; their masks belong only to their supplied source image. Never reuse those coordinates on a new composition.

Do not clear a large rectangle behind a moving person: it can erase labels and highlights. Isolate complete shapes, protect fixed artwork, and inspect the full sweep of the motion. Keep connected arms and legs connected at their joints. If raster cutouts cannot give a convincing movement, simplify the action or generate suitable component layers with the image tool.

## Verify and deliver

Run `python scripts/inspect_gif.py path/to/output.gif --contact-sheet path/to/proof.jpg`. Inspect the contact sheet **and the animated GIF**, including intermediate frames around turns, reveals, and resets. Check every limb and label, protected ink, color stability, requested order, final hold, total duration, and infinite looping. A contact sheet or successful render alone does not establish good motion.

Deliver the PNG when drawing, and the looping GIF when animating; include an inline preview where supported. For a set, a small gallery and ZIP are useful. On revision, update the gallery and ZIP as well as the individual file, and use a versioned preview to avoid showing a cached animation. Keep scripts and recipes alongside the assets so further edits are reproducible.

## Portability

All paths in this skill are relative to its folder. Python helpers require Pillow and NumPy (`requirements.txt`); they run locally without credentials or network access. See `README.md` for Codex and Claude installation. The optional `agents/openai.yaml` is UI metadata only; Claude reads the same `SKILL.md` directly.
