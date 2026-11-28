# Explore the return-time geometry

Extract `construction-explorer.zip` and open `index.html` in a modern browser. Choose a level and center to see exact integer indices and distances. Drag the view-angle slider to rotate the projection, or use **Rotate** and **Pause**. The explorer works offline and includes a link to the original source.

The opening view compares the level-3 center 4608 with the power of two 4096. The distance of 512 exceeds the range where this center can contribute to the exponent. The corresponding canonical gap 4092 is just four away from 4096. The diagram represents point positions scaled by D, with the vertical stems marking the height of the exponent plateau.

The GIF depicts this worked example from rotating angles. Rebuild it with `python3 render.py` when Pillow is available.
