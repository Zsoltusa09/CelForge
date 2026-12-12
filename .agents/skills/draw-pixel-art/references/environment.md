# Game scenes

Lock horizon, pixel scale, walkable area and light direction. Design foreground, action plane and distant bands separately. Give distant features quieter values and intentional shapes. Keep enough negative space for the hero. Carry brick courses around corners. Darken under tree roots and overlap a few grass blades with the base of each shoe.

Define several silhouettes. Mirror only when lighting remains consistent. Example:

    define grass [".2.","121","131"]
    variant tuft grass x
    scatter grass 0 52 96 10 70 42
    scatter tuft 0 55 96 7 34 8

Scatter samples origins with replacement. Keep margins, use masks to reserve paths and inspect overlap. Break recurring patterns manually. For tiles use a 3×3 repetition and mixed neighbours. Inspect both axes, corners and repeated landmarks.

For parallax give each plane an independent anchor track and use follow with different travel distances. Leave extra artwork at edges or split the camera into shots. Check each plane for exposed gaps. Study 25 shows layered tree depth. Study 26 shows value grouping at dusk.
