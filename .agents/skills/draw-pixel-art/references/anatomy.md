# Build an articulated character

For cinematic full bodies try 160–192 px tall unless constrained. For game sprites preserve the target resolution. Keep a model sheet for the views and expressions actually used. Mark head, rib cage, pelvis, supporting heel and prop grip. Compare distances in head units. The relative heights of the shoulders and hips show which leg bears weight.

Place named anchors at changed poses. A limb connects two tracks with a taper across the timeline. Use a separate layer for each overlap or depth change. Example for the selected frame:

    anchor elbow 30 55
    anchor wrist 44 55
    bone elbow wrist 14

Set later keys with at, then issue limb elbow wrist 4 3 once on the limb layer. The engine interpolates positions by elapsed time. Add a breakdown when the elbow should travel in an arc. Shortening in projection can deliberately trip the length check. Repaint the joint, sleeve opening, palm and finger overlaps. A moving flat cutout will lose the turn.

For a jump, compress hips and knees before toe-off. Open the legs before landing, keep the shadow grounded and bend on impact. See motion.md for a timed example.
