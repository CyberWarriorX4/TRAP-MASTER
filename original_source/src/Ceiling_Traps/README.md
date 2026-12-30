# Trap Master · Ceiling Traps

Open Preview.html after extracting the full directory. Select a trap, pause playback, step through frames or display the collision overlay. The viewer reads only local images.

Each numbered PNG is a standalone preview of a usable pose with its origin at the top centre of a 128 × 128 transparent cell. Place it at (mountX − 64, mountY). For instance, a 64 × 64 instance uses half scale. Use nearest-neighbour sampling, integer scaling, no mipmaps and no automatic trimming. Some transparent space is reserved for motion. Props remain aligned to their mounts.

Each neighbouring JSON file contains the preview frame index, sheet path, frame durations and collision primitives. The global manifest lists the same data for all 50 assets. Paths are relative to this directory. Item 01 is static. For every other item, Animation_Frames contains one folder per trap with numbered PNG frames and a single-row sheet. Read cells from left to right starting at index zero. The phase tags describe suggested playback cues. Use the final transition back to the first frame to finish retraction, or run a sequence in reverse. For repeating machinery loop the whole strip. Triggered falls may hold at frame zero while idle and reset at the end.

Frame coordinates are in pixels from the cell's top left, positive Y downward. Rectangles use x, y, w, h. Circles use centre x, y and radius r. Polygons list their vertices in points. Apply the sprite transform to every collider including when the mount itself moves. A frame can have several independent shapes or none. Only dangerous surfaces and magic triggers have hitboxes. Housings, decorative chains and guides are deliberately safe. Use damage, invert, warp and freeze as gameplay event names.

The game uses Builder slots 51–100 for pack IDs 01–50. Original game controls and existing Builder slots remain available.
