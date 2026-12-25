# vroid-character

A free skill that helps your AI build an anime character in VRoid Studio from 1 drawing.

I can't model in 3D. These are the steps that worked for me, from the QuantumLab video "I Can't Model in 3D. 4 AIs Built My Anime Character". On my 1 character they got close enough to recognize, not an exact match.

## What it does

1. Cuts up the drawing into small parts.
2. Puts a numbered grid on the body, to find out which spot is which.
3. Paints, zone by zone.
4. Checks it from every side against the drawing.

## What you need

- 1 character drawing that you have the rights to use.
- [VRoid Studio](https://vroid.com/en/studio) (free).
- An AI app that can use skills and control apps on your computer. I used Claude Code and Codex, both on paid plans.
- [uv](https://docs.astral.sh/uv/) (free). It runs the 3 small scripts and fetches what they need.

The builds behind these steps were made on a Mac, with VRoid Studio 2.17.1. I wrote the skill after them and tested its scripts, but nobody has run it from start to finish yet. If something breaks, tell me in the video's comments.

## Install

On this page, choose **Code**, then **Download ZIP**, and unzip it. Rename the folder from `vroid-character-main` to `vroid-character`.

- **Claude Code:** move the folder to `~/.claude/skills/vroid-character`, start a new session, then type `/vroid-character` and the path of your drawing, for example `~/Pictures/my-character.png`.
- **Codex:** move the folder to `~/.agents/skills/vroid-character`, start a new session, then ask it to use the vroid-character skill with the path of your drawing.

The AI will ask to control your screen while it works in VRoid. Watch it, and save your own VRoid models first.

## Check the scripts

From this folder:

```bash
uv run scripts/test.py
```

## License

MIT for the text and scripts in this folder. It doesn't cover VRoid Studio, its presets or your drawing. This project is not made by, or connected to, pixiv or VRoid.
