# Working inside VRoid Studio

Checked with VRoid Studio 2.17.1 on a Mac. Other versions and screens can differ, so take a screenshot before you click, and never reuse a position from another session.

## Clicks and typing

| Do | Don't |
| --- | --- |
| Get full control of the screen while you work in VRoid, and give it back when you are done | Count on clicks sent in the background: VRoid can ignore them |
| Set a slider by typing: double-click its value, select all, type, Return, then zoom in to check | Drag the slider's knob |
| Type a color as 6 digits without `#`, after clearing the field | Click near an open color picker: a stray click changes the color |
| Drag as mouse down, a few small moves, mouse up | Jump from start to end in 1 step |
| Click again if the first click after a window change did nothing | Assume a click worked without looking |

## Saving

- Save from the menu (Save or Save As). The `*` in the window title goes away when it worked. Cmd+S sometimes does nothing.
- The file windows may only reach normal folders such as Downloads. Make a new folder there for this character, save into it, then copy the file to the project. Copy a picture you want to import there first. If a window asks to replace a file, cancel and use another name.
- Read the highlighted file name before you press Return. New downloads move the rows.

## Camera

- Keys: 1 front, 3 side, 9 back, 4 and 6 turn, 8 and 2 tilt. Scroll to zoom. There is no reliable way to pan.
- The texture editor shows the face up close.

## Textures

- Right-click a layer for Import, Export, Export Guide, Duplicate, Rename and Delete.
- An exported guide looks black in most viewers, because the pieces are transparent. That is normal.
- Open a closed "Texture" section before you use its menu. An export from a closed section fails without a message.
- Pick the cursor tool before you click on the model, or you will paint on it.
- Not every item is 2048 × 2048. Match the size of the guide, and resize masks with "nearest" so the edges stay sharp.

## Clothes

- A body suit can carry a fitted top, a belt, shorts, gloves and leg armor.
- A hoodie or coat adds volume. Cut a short, open jacket out of it with transparency.
- A jacket's skin mask decides which skin you see. Black hides skin. An all-white mask shows all of it. Don't switch the mask off: that hides the whole body.
- To remove part of an item with transparency, also hide the original layer under it.

## Face and hair

- Presets change how old a face looks more than sliders do. Try a clean winged eyeliner, light lashes, a double lid and a nose with a shaded bridge.
- An iris that is much smaller than normal looks startled.
- Paint long eyeliner wings on the face layer. The eyeliner's own shape ends at the lid.
- Give each hair group a name. Freehand groups have no length or volume slider.
- Lower the rim light. A strong one leaves grey lines around the character.

## Export

- Export as VRM, choose the version the user's app needs (1.0 is newer, some games still read 0.x), and scroll down to the last button.
- The license fields are the user's decision. Ask.
