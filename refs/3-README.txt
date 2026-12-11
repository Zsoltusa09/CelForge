PIXEL BURST FX LITE  v1.0  (free sample)
========================================
6 animated pixel-art effects in 2 colourways (fire, ice) + a greyscale index set. 64x64 frames. CC0.

FULL PACK: 24 effects x 6 colourways (fire, ice, arcane, toxic, holy, shadow) + greyscale index set:
  https://scrappystudio.itch.io/pixel-burst-fx

FOLDERS
  sheets/<colourway>/<effect>_<colourway>.png   horizontal sprite strip, 64x64 frames
  sheets/<colourway>/<effect>_<colourway>.json  frame rects + per-frame duration (ms), fps, loop flag
  frames/<colourway>/<effect>/                  every frame as its own PNG
  effects.json                                  frame count, suggested fps, loop or one-shot
  preview.html                                  open in a browser to watch every effect

INDEX SET
  index_gray uses grey levels 51/102/153/204/255: map level 1..5 to any 5 colours with a palette-swap shader.
  smoke_puff (and the explosion smoke) use a neutral grey smoke ramp in every colourway.

IMPORT TIPS
  Godot 4:  AnimatedSprite2D > SpriteFrames > "Add frames from sprite sheet", Horizontal = frame count, Vertical = 1.
  Unity:    Sprite Mode = Multiple, Filter = Point, Compression = None, slice Grid By Cell Size 64x64.
  GameMaker: import strip, "Convert to Frames", width/height 64.
  Use nearest-neighbour (point) filtering and integer scaling to keep pixels crisp.

EFFECTS (frames @ suggested fps)
  explosion        12 frames @ 14 fps  one-shot  Fireball burst with sparks and rising smoke
  hit_spark         7 frames @ 18 fps  one-shot  Fast radial hit / impact spark
  slash             8 frames @ 18 fps  one-shot  Crescent weapon swing arc
  smoke_puff       10 frames @ 12 fps  one-shot  Soft smoke puff (neutral colours)
  magic_burst      10 frames @ 14 fps  one-shot  Twinkling star burst
  pickup_sparkle   12 frames @ 12 fps  loop      Item / coin twinkle (loop)

LICENSE
  CC0 1.0 - see LICENSE.txt. Commercial use OK, no credit needed.

ABOUT
  Made by an AI assistant: every effect is drawn by procedural Python code (particles, shapes and
  noise, quantised to hand-picked 5-colour ramps) and was checked frame by frame. No image-generation
  models or third-party art were used.

Like it? The full pack has 18 more effects (lightning, portal, shield pop, level up, teleport,
flame, heal, charge-up and more) and 4 more colourways:
  https://scrappystudio.itch.io/pixel-burst-fx
