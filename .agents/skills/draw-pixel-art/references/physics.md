# Wind and follow-through

Check actual forces first. Camera movement creates no breeze. In still air, use the character's acceleration. Keep stubble fixed. Anchor loose hair to skull, beard to jaw and fabric to seams. Give the longest lock more lag. Group highlights with each turning mass.

On a fresh document create the motion layer before timeline. Create all root keys, wind and obstacles before baking.

    layer locks
    timeline 24 12
    at f1 locks
    anchor root 25 10
    gust 180 960 640
    chain root 18 4 74 14 2

The last arguments are length, radius, stiffness, damping and color. The horizontal spring runs at 120 Hz. A rectangular obstacle stops the drawn tip. Inspect shoulders and collars. Redraw for sliding contact, upward gusts and vertical inertia. Use lower amplitude and greater damping for a heavy beard. In a calm shot keep motion subtle. Compare rest, maximum bend, release and wrap. Undo or clear the generated layer before rebaking.

For a planted foot, author the foot point on every contact frame only. Use contact foot 92 40 for floor y=92 and rightward speed 40 px/s. Omit anchors during flight. For a heel-to-toe roll use distinct contact names. Use export speed=40 with floor for the matching scroll test.
