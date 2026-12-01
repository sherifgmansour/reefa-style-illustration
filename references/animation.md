# Subtle motion that explains the idea

Animate the causal relationship, not every object. Preserve the chosen highlight colour throughout the loop; use lime only when no colour was specified. The bundled examples use lime, but their palette is not mandatory for new artwork. Keep the framing, typography, white background and most ink still. Typical outputs are 960×640, 20 fps and 4–6 seconds; adapt to the message and requested format. Hold the completed idea for 1–2 seconds. A deliberate clear-and-replay is appropriate for a build; a gait or wobble needs a continuous loop.

## Proven sequences

- **Unfinished journey:** three dashes appear left to right; three emphasis ticks appear together over the plank; the final three dashes appear toward the flag; hold two seconds; clear only those marks; repeat. This example demonstrates a three-stage reveal. The source had an extra short dash before the plank, which the recipe removes to meet the requested count.
- **Human–AI collaboration:** person draws a circle; upper arrow traces to the agent; agent raises its pointing arm; lower arrow traces back to the person; hold, then reset. The pen must move with the circle drawing; simply revealing arrows misses two actions.
- **1× versus 3×:** walker and runner have different cadence, with the runner three times as fast. Keep both video frames and speed highlights fixed. No captions beneath the frames unless requested.
- **Product gap:** rotate the entire unstable upper stack gently about its contact point while the stable base stays still.
- **Story gap / portfolio / shared interpretations:** progressively reveal the relationships. Use a build when articulated motion would distract from the explanation.

## Layer discipline

1. Inspect the original at full size. Record source dimensions and use source coordinates consistently.
2. Mark a complete silhouette for every moving element, including thin extremities, antialiasing and highlighter spill. Include blank space around it, but exclude neighboring objects.
3. Erase only the selected original artwork. Broad clearing rectangles erased part of the 3× highlight in an early iteration. A narrow limb mask cut off a leg and a front arm. Both failures were visible in intermediate frames even when the endpoint looked plausible.
4. Export a proof of each isolated layer before animation. For limb motion, keep the attachment point anchored and move the pen/hand with the arm. Check how layers overlap at the joint.
5. Declare protected regions such as speed labels, controls, and fixed frames. Compare them across the full frame sequence where possible. Transform transparent layers rather than white rectangular crops.
6. Use one palette for the whole GIF, rather than quantizing each frame independently. GIF writers may merge identical frames; verify total duration, not an assumed frame count. Keep the final hold even if it becomes one long-duration frame.

## Reusable reveal renderer

`scripts/animate_reveals.py RECIPE.json --output OUTPUT.gif` composites source-image rectangles on a white base. It is deliberately narrow: use it for separated marks on white paper. For overlapping artwork, supply a different renderer with accurate masks or layered assets. It rejects rectangles that overlap declared protected regions.

Recipe paths resolve relative to the JSON file. Coordinates are in source pixels. Fields:

- `source`: original PNG path.
- `size`: output width and height; preserve aspect ratio.
- `fps`, `duration`: frame rate and seconds (GIF delays must be whole centiseconds).
- `reset_at`: time when all animated marks disappear. The interval after the last completed event and before this time is the final hold.
- `events`: each has `box: [left, top, right, bottom]`, `start`, `draw_seconds`, and `mode: left-to-right | right-to-left | appear`.
- `remove`: optional rectangles permanently omitted from the output, e.g. an extra dash.
- `protected`: rectangles which neither events nor removals may touch.

For a new picture, choose coordinates by inspecting it; do not scale a prior recipe and assume the outlines match. More complex reproduction scripts live in `examples/recipes/` as adaptable examples, not generic motion primitives.

## Review

Inspect the animated output at presentation size and enlarged crops around moving hands, feet, thin strokes and labels. Check the beginning, each action, midpoint of motion, final hold, and reset. Avoid flashing, unintended color changes, torn strokes, residual ink, ghost limbs, white rectangles, and accidental cropping. Provide a static PNG alongside the animation when useful for reduced-motion use.
