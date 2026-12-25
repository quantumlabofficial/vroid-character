---
name: vroid-character
description: Build an anime character in VRoid Studio from 1 drawing. Use when the user has a character drawing or reference sheet and wants a 3D VRM model of it, or wants to improve a VRoid model that does not look like its drawing yet.
---

# VRoid character from 1 drawing

You build the user's character in VRoid Studio, a free app for anime characters. VRoid supplies the body and the bones. You supply the likeness: the face, the hair, the painted clothes and the checks.

Read [vroid-gui.md](vroid-gui.md) before your first click in VRoid.

## What you need

- 1 drawing of the character. A sheet with a front view, a side view, a back view and a face close-up works best. More than 1 drawing of the same character is fine. If they differ in clothes, hair or colors, ask the user which one to follow. If there is no drawing, ask for one and stop.
- VRoid Studio, installed by the user.
- Permission to control the screen. Working in the background fails in VRoid: its window can stay black, and it can ignore clicks. Plan for full control of the screen. It can take an hour or more, so tell the user before you start.
- `uv` (free) to run the 3 scripts. It fetches Python and what they need by itself. If `uv --version` fails, ask the user to install it from https://docs.astral.sh/uv/.

Ask once, before you start: the character's name, whether the user has the rights to the drawing, and where the drawing is saved. The scripts need the original file, not a picture pasted into the chat.

`SKILL` in the commands below is the folder this file is in. Put everything you make in 1 folder for this character, not in the skill's folder.

## 0. Protect what exists

- If VRoid is open with unsaved work (a `*` in the window title), stop and ask the user to save it or say what to do.
- Start a new model from a base model. Never edit or overwrite a model that is already there. To improve one, use Save As with a new name first and work on the copy.
- When you close an editor, choose "Save as new item". "Overwrite" changes the item in every model that uses it.
- Each "Save as new item" adds 1 more copy to the user's Custom list, so save when an area is done, not after every try. Look at the ticks in that window first. A changed hair texture may not be ticked, so tick it yourself.
- Give the file its own name, save it early, and save after each area.
- Write down the start time, so the user can see how long it took.

## 1. Cut up the drawing

Cut the drawing into small parts, so each part can be compared with 1 spot on the model.

1. List the parts in a JSON file: `{"face-front": [x, y, width, height], …}`, in pixels of the original file. Your view of a big picture may be scaled down, so check its real size first. Aim for the head from each side, each eye with its make-up, the nose and lips, the bangs, the hair from the side, each piece of clothing, each prop, each drawn expression, and each color swatch in its own box, inside its edge.
   Add 1 small box for each material (jacket, boots, skin, hair), placed on flat color: no outline, no shine, no background. Name it `color-…`.
2. Run `uv run "SKILL/scripts/cut.py" drawing.png parts.json parts/`. It saves each part and the average color of its middle in `parts/colors.json`. Use a separate JSON file and a separate folder for each drawing, or the second one overwrites the colors of the first.
3. Look at every part. `parts/all-parts.png` shows them all with their names. Open the ones that look wrong, and fix those that cut something off. Check that each `color-…` box shows only its own material. Expect 2 or 3 rounds.

Pick colors only from the `color-…` boxes and the swatches in `colors.json`. The average of a bigger part mixes in outlines and paper, so it is wrong.

## 2. Put a grid on the body

A texture in VRoid is a flat picture wrapped around the body. Before you paint one, find out which spot of the picture lands where.

1. In VRoid, first set the face and body sliders. Type the values and keep them in a table. Then add the first item you will paint (see Clothes in [vroid-gui.md](vroid-gui.md)) and export its guide from the layer menu. Its size is the size of the texture: often 2048 × 2048, but a face is 1024 × 1024 and boots can be 512 × 512.
2. Run `uv run "SKILL/scripts/islands.py" guide-suit.png masks-suit/`. You get 1 mask for each separate piece of the pattern, and `guide-view.png`, which shows the pieces in white. `pieces.json` lists where each mask sits (x, y, width, height), so you can match a grid cell to its mask. Use a new folder for each item, or old masks get mixed in.
3. Run `uv run "SKILL/scripts/grid.py" grid-suit.png 2048 2048` with the width and height of the guide. It makes a grid with a label in each cell, such as `G5`.
4. Add the grid as a new layer on the same item: click the small picture icon next to "Layers" and choose the file. Don't use right-click > Import for this. It replaces the picture in the layer you clicked.
5. Turn the model and read the labels: which cell is the left knee, the zip, the back of the hand? Write the answers down as a table, with the mask each one belongs to.
6. Delete the grid layer.

Two items never share a map, so map and paint 1 item at a time: keep this item open, paint it (step 3), save it, and then do step 2 for the next item.

## 3. Paint, zone by zone

Finish a zone before you start the next. Start with the item that is still open from step 2. A good order is suit or top, jacket, gloves, legs, boots, then face, hair, props.

- Write 1 script per item that draws its picture from the parts, the map and the masks. A script can be run again; a brush stroke can't. Redraw each detail in clean shapes. Don't paste the parts themselves: they carry the paper behind them.
- 1 picture per item is enough when a script draws it. Use a separate layer only for a part you want to switch on and off, such as a glow.
- Clip each detail to its own mask, so a stripe on the sleeve doesn't cross into the hood. Let the base color run a few pixels past the mask, so no thin gap shows at a seam.
- The first time, add your picture as a new layer with the picture icon. After you run the script again, right-click that same layer > Import, which replaces the old picture. Turn the model, and look before you go on.
- Hair makes or breaks the likeness. Preset hair looks smooth and flat. Strokes drawn in named groups (crown, bangs, sides, back) follow the drawing better. If drawing strokes fails, start from the closest preset and add strokes for the bangs and the outer tips.
- For long, straight hair, let VRoid make the strands: see Procedural hair in [vroid-gui.md](vroid-gui.md). Then look from the back and the side. If the preset hair ends higher than the long strands, it leaves a step.
- VRoid has no tool for some props. Start from the nearest accessory (a hat can become an ear cup), then scale and paint it. A headband or headset can also be made of 2 hair strands: see Procedural hair in [vroid-gui.md](vroid-gui.md).
- Expressions come last. Match each face in the drawing to a preset expression (neutral, happy, surprised, angry), then check that nothing cuts through the face.

## 4. Check it from every side

1. Frame the model like each part from step 1: front, side, three-quarter, back, and the eye up close. Take the pictures in VRoid's Photo Booth (see [vroid-gui.md](vroid-gui.md)). You can't pan reliably. For the whole body, zoom out until the boots show. For the face and the eyes, zoom in until the head reaches the top of the view. Then crop each picture like its part.
2. Put the two pictures side by side. List what differs, biggest first.
3. Fix at least the first 3 items on the list. Look again.
4. Stop when a round finds nothing you can see at normal size, or after 5 rounds. Tell the user what still differs.

Common misses: the hair is too smooth, the bangs are 1 blunt block, the back hair has a step, the face is too young, shoulder armor points the wrong way, the hands look like mittens, the armor is only painted on, and the laugh looks angry.

Export a VRM only after the user has seen the model and said yes. Check that it opens, moves and shows its expressions in the app the user wants it for, or in any VRM viewer.

## Report

Tell the user, in plain words: the file names, the time it took, what matches the drawing, what doesn't yet, and which extra copies are left in their Custom list. Don't call it an exact match unless they do.

## Rights

- The drawing and the finished character belong to the user, or to whoever owns the drawing. Check before you publish.
- VRoid Studio's own presets come with pixiv's terms. Read them at vroid.com before you sell or share a model.
- This skill is not made by, or connected to, pixiv or VRoid.
