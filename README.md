<h1 align="center">vroid-character</h1>

<p align="center"><b>A free skill that helps your AI build an anime character in VRoid Studio from 1 drawing.</b><br>For Claude Code and Codex.</p>

<p align="center"><a href="#install">Install</a> · <a href="#how-it-works">How it works</a> · <a href="#what-you-need">What you need</a> · <a href="#what-to-expect">What to expect</a></p>

![A drawing of an anime character on the left, turning into a wireframe and then a finished 3D model on the right](images/drawing-to-3d-anime-character-vroid-ai-skill.jpg)

I can't model in 3D. These are the steps that worked for me, from the QuantumLab video ["GPT-6.3 Astra vs Claude: 4 AIs Built My Anime Character"](https://youtu.be/anvVdJqlz3s).

## How it works

| 1. Cut up the drawing | 2. Put a grid on the body |
| --- | --- |
| ![Character drawing cut into 37 small parts: faces, eyes, lips, hair, jacket, gloves, boots and colors](images/step-1-character-drawing-cut-into-parts.jpg) | ![Numbered grid on a VRoid body, with a line from the knee to cell N12 on the flat texture](images/step-2-numbered-grid-on-vroid-body.jpg) |
| Small parts are easier to match than 1 big picture. | The numbers show which spot of the flat picture lands where. |

| 3. Paint, zone by zone | 4. Check it against the drawing |
| --- | --- |
| ![3D character with face, jacket, gloves and boots labeled, next to the painted clothes texture](images/step-3-painted-vroid-clothes-texture.jpg) | ![The drawing of the character's face next to the face of the 3D model](images/step-4-drawing-next-to-3d-model.jpg) |
| Clothes, boots, face, hair. 1 zone at a time. | From every side. Fix the biggest differences, then look again. |

The pictures of steps 2 and 3 are replays made for the video, on a finished model. Your AI works inside VRoid Studio.

## What you need

- **1 character drawing** that you have the rights to use. A sheet with front, side and back views works best.
- **[VRoid Studio](https://vroid.com/en/studio)** (free).
- **An AI app** that can use skills and control apps on your computer. I used Claude Code and Codex, both on paid plans.
- **[uv](https://docs.astral.sh/uv/)** (free). It runs the 3 small scripts and fetches what they need.

## Install

On this page, choose **Code**, then **Download ZIP**, and unzip it. Rename the folder from `vroid-character-main` to `vroid-character`. Then:

| Your app | Move the folder to | Start a new session and type |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/vroid-character` | `/vroid-character ~/Pictures/my-character.png` |
| Codex | `~/.agents/skills/vroid-character` | `$vroid-character ~/Pictures/my-character.png` |

These folders are hidden, and may not exist yet. The easy way: ask your AI app to move the unzipped folder there for you.

The AI will ask to control your screen while it works in VRoid. Plan 1 to 2 hours when you don't need the computer. Watch it, and save your own VRoid models first.

## What to expect

![4 versions of the same 3D anime character side by side, built by Claude Opus 5.5, Claude Fable 5.2, GPT-6.3 Astra and Claude Opus 5.6](images/4-ai-models-built-the-same-anime-character.jpg)

4 AI models built the same character for the video. Number 3 used an early, private version of this skill, plus my notes. Numbers 1, 2 and 4 were built without it.

- On my 2 characters so far, the result was close enough to recognize, not an exact match. Hair and face are the hardest parts.
- The builds were made on a Mac, with VRoid Studio 2.17.1.
- After the video builds, Claude Opus 5.6 ran the skill once on a new character, from the drawings to a saved VRoid model. It took 1 hour 27 minutes: 47 minutes in VRoid, and about 38 minutes mostly waiting for me to allow screen access. It didn't export a VRM file in that run. I then fixed the steps that were wrong or missing. The fixed version hasn't had a full run yet. If something breaks, tell me in the video's comments.

## What's inside

| File | What it does |
| --- | --- |
| [SKILL.md](SKILL.md) | The steps, from start to finish |
| [vroid-gui.md](vroid-gui.md) | How to work inside VRoid Studio |
| [scripts](scripts) | Cut the drawing, make the grid, make the paint masks |

To check that the scripts work on your computer, run this from the folder:

```bash
uv run scripts/test.py
```

## License

MIT for the text and scripts. It doesn't cover the pictures in `images`, the character in them (Rin), VRoid Studio, its presets or your drawing. This project is not made by, or connected to, pixiv or VRoid.
