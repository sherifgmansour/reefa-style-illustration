# Reefa-style illustration

Turn an idea into a loose black-marker illustration with pale-lime highlights, then animate its key action subtly. This is one portable `SKILL.md` package for Codex, Claude Code, and other agents that support skills or can read Markdown instructions.

![Sequential journey build](examples/animated/02-shipped-unfinished-journey.gif)

## Install

Clone this repository into a permanent local directory, then run:

```sh
python3 scripts/install.py --agent both
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

The installer links this folder into `~/.codex/skills/reefa-style-illustration` and `~/.claude/skills/reefa-style-illustration`. Use `--agent codex` or `--agent claude` for just one. It refuses to replace an existing unrelated skill. Keep the cloned folder in place. Restart the agent or start a new session if it does not discover the skill immediately.

For a project-scoped setup, copy this package into `.claude/skills/reefa-style-illustration/` or your agent's project skill directory instead. Agents without skill discovery can read `SKILL.md` and its linked resources directly.

## Use

Claude Code:

```text
/reefa-style-illustration Illustrate three teams imagining the same agent differently.
```

Codex:

```text
$reefa-style-illustration Draw an unfinished customer journey, then animate the path appearing in stages.
```

Useful requests:

- “First brainstorm two metaphors for this idea; don't draw yet.”
- “Draw the preferred concept in Reefa style, no text.”
- “Animate the three dashes, then the plank ticks, then the final dashes. Hold two seconds and repeat.”
- “Keep the image and labels fixed; only animate the arm pointing.”

Image generation depends on the host's available image tool. The skill provides a portable prompt and retained reference, not an API subscription or an image model. A Claude environment without an image generator can plan the illustration and animate supplied artwork, but needs a connected image-generation tool to draw a new raster illustration. No credentials are included.

## Reproduce the approved reveal

```sh
.venv/bin/python scripts/animate_reveals.py examples/recipes/unfinished-journey.json --output scratch/journey.gif
.venv/bin/python scripts/inspect_gif.py scratch/journey.gif --contact-sheet scratch/journey-proof.jpg
```

The general helper handles sequential reveals on white paper. The asset-specific Python recipes also preserve the gait, collaboration loop, story reveal, portfolio reveal, thought bubbles and brick wobble developed in the original session. They use relative paths, not a particular user's machine or an agent-specific runtime. Execute them from any working directory with Pillow and NumPy installed. Rendering the articulated gait may take a minute.

## Gallery

| Illustration | Animated example |
| --- | --- |
| Accelerated discovery | ![Walker and runner](examples/animated/01-accelerated-discovery.gif) |
| Story gaps | ![Widening the frame](examples/animated/03a-story-widen-the-frame.gif) |
| Product gaps | ![Unstable bricks](examples/animated/03b-product-bricks-do-not-fit.gif) |
| Portfolio effects | ![Shared puzzle](examples/animated/04-capability-reshapes-portfolio.gif) |
| Shared interpretations | ![Thought bubbles](examples/animated/05-shared-interpretations-table.gif) |
| Human–AI collaboration | ![Collaboration loop](examples/animated/06-human-ai-shared-draft.gif) |

The strongest approved animation pattern is the unfinished-journey build at the top. Other examples are iterations, useful for showing different techniques. Every original still is in `examples/stills/`; exact generation prompts are in `examples/generation-prompts.json`.

## Reference and rights

The visual reference was supplied by the user from *The art of working with stakeholders.key*. This repository retains one reference image, newly generated illustrations, prompts, and animation code. It does not include the full Keynote, private Confluence pages, transcripts, or credentials. No open-source license is asserted for the reference artwork or repository; keep the repository private unless the owner chooses otherwise and has the appropriate rights.

Portability reference: [Anthropic Agent Skills documentation](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).
