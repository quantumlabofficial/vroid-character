# Working inside VRoid Studio

Checked with VRoid Studio 2.17.1 on a Mac. Other versions and screens can differ, so take a screenshot before you click, and never reuse a position from another session.

## Clicks and typing

| Do | Don't |
| --- | --- |
| Get full control of the screen while you work in VRoid, and give it back when you are done | Count on background control: VRoid's window can stay black, and it can ignore clicks |
| Set a slider by typing: double-click its value, select all, type, Return, then zoom in to check | Drag the slider's knob |
| Type a color as 6 digits without `#`, after clearing the field | Click near an open color picker: a stray click changes the color |
| Drag as mouse down, a few small moves, mouse up | Jump from start to end in 1 step |
| Click again if the first click after a window change did nothing. Photo Booth can need 10 seconds to open, so wait and look first | Assume a click worked without looking |
| After you scroll a panel, wait 3 seconds and look again: it keeps moving | Click a slider while its panel still moves: you change the wrong one |

## Saving

- Save from the menu (Save or Save As). The `*` in the window title goes away when it worked. Cmd+S sometimes does nothing.
- The file windows may only reach normal folders such as Downloads. Make a new folder there for this character, save into it, then copy the file to the character's main folder. Copy a picture you want to import there first. If a window asks to replace a file, cancel and use another name.
- If you can't open the new folder in the save window, open it once in an import window. The next save window starts there.
- Read the highlighted file name before you press Return. New downloads move the rows.
- After "Close without saving", check the item list, for example Dresses. An "Unsaved Item" can still be selected there. If so, click the item you want before you save the model.

## Camera

- Keys: 1 front, 3 side, 7 top, 4 and 6 turn, 8 and 2 tilt. 9 turns to the opposite side of the view you are in, so press 1 and then 9 for the back.
- 5 switches perspective on and off. Without perspective, the model is easier to compare with a flat reference sheet.
- Click the empty view first. The keys do nothing while a slider's value is selected.
- Scroll to zoom, in several small steps. The view zooms toward the chest, so stop when the head reaches the top. There is no reliable way to pan.

## Photo Booth

- Open it with the camera icon at the top right. Keys 1, 3 and 9 work there too.
- Set Pic Size to 3000 × 3000. Under Facial Expression, turn Blink off. The round camera button takes the picture.
- Save the front, side, back and face each time you check. It also has poses, and a slider for each expression.

## Textures

- Next to "Layers", the picture icon adds a picture as a new layer on top.
- Right-click a layer for Import (it replaces the picture in that layer), Export, Export Guide, Duplicate, Rename and Delete.
- An exported guide looks black in most viewers, because the pieces are transparent. That is normal.
- Open a closed "Texture" section before you use its menu. An export from a closed section fails without a message.
- The texture editor opens with the brush picked. Pick the cursor tool before you click on the model, or you will paint on it.
- Not every item is 2048 × 2048. Match the size of the guide, and resize masks with "nearest" so the edges stay sharp.

## Clothes

- A body suit can carry a fitted top, a belt, shorts, gloves and leg armor. Find it under Outfit > Dresses > Custom > Create New > Leather Suit.
- Armor needs volume, not only paint. "Add a Template", at the bottom of the texture editor's list, stacks up to 5 templates in 1 item. A second Leather Suit with more bulk, see-through except for the plates, makes raised armor. A Long Coat (Stand-up Collar), see-through except for some parts, makes a collar and hip guards.
- Heeled boots: make the suit's feet see-through, or they stick out of the boots.
- A hoodie or coat adds volume. Cut a short, open jacket out of it with transparency.
- A jacket's skin mask decides which skin you see. Black hides skin. An all-white mask shows all of it. Don't switch the mask off: that hides the whole body.
- To remove part of an item with transparency, also hide the original layer under it.

## Face and hair

- Presets change how old a face looks more than sliders do. Try a clean winged eyeliner, light lashes, a double lid and a nose with a shaded bridge.
- An iris that is much smaller than normal looks startled.
- Paint long eyeliner wings on the face layer. The eyeliner's own shape ends at the lid.
- Give each hair group a name. Freehand groups have no length or volume slider.
- Lower the rim light. A strong one leaves grey lines around the character.

## Procedural hair

In the hair editor, "Add Procedural Hair Guides" makes a whole group of strands from sliders.

| To make | Start with |
| --- | --- |
| Hip-length back hair | Height 1.05, Position 85, Interval 190, Hair Count 20 |
| A headband with ear cups | Height 0.235, Position 90, Interval 180, Hair Count 2, and its own material with a see-through texture |

Height sets the length. Position and Interval set where the strands grow. These values are from 1 character, so look and adjust.

## Export

- Export as VRM, choose the version the user's app needs (1.0 is newer, some games still read 0.x), and scroll down to the last button.
- The license fields are the user's decision. Ask.
