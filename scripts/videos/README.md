# Opening animation of the About page

A 15-second silent animation opens the About page (`notes/index.md`), after its first paragraph. Three
equations of the notes are written one at a time; each shrinks to a caption while its drawing draws itself
above it, under the words DESIGN, BUILD and FLY; something in the drawing moves as the equation says; and the
course title sets below the row. It follows the course animation of the AAE251 notes (same palette, line
weights, timing rules and title block).

| Slot | Equation (page, section) | Drawing and what moves |
|---|---|---|
| Design | $W/S = \tfrac12 \rho V_s^2 C_{L_\text{max}}$ (2.2, Stall speed) | Constraint diagram, power loading against wing loading. The stall line moves out as $V_s^2$, the design space grows with it, then the design point (page 2.3: the stall and takeoff corner divided by 1.1) |
| Build | $\sigma_b = M/Z$ (8.2, Stresses in a round spar) | The aircraft from ahead, high wing with ribs and spar. Elliptic lift grows on each half wing; the wing bends as the double integral of the moment; the moment diagram (integral of the shear) grows below, carried across the fuselage |
| Fly | $t = E_\text{usable}/P_\text{bat}$ (9.1, Endurance and range) | Lap course from above with two pylons and a battery. The site's aircraft mark flies one lap at constant speed while the battery drains at a constant rate |

| File | What it is |
|---|---|
| `intro_video.py` | The scene `CourseIntro`, with its drawing helpers. The script asserts the motion (the stall line at $V_s^2$, the beam solution, the constant speed and drain), that every drawing stays in its box, and that the times add to 15.000 s in whole frames |
| `render.sh` | Copies the scene outside OneDrive, renders it at 1920 x 1080 and 30 frames per second, stops unless it has 450 frames, and copies the video (`quickcheck/intro-video.mp4`) and its last frame (`quickcheck/intro-video-poster.png`) into the book |

The player page `quickcheck/intro-video.html` is written by hand: controls, no sound, no autoplay, no loop.

## Commands

```bash
# the media folder must be outside OneDrive
scripts/videos/render.sh ~/aae451_work/intro_video/final
```

A draft at a quarter of the pixels:

```bash
mkdir -p ~/aae451_work/intro_video/src && cp scripts/videos/intro_video.py ~/aae451_work/intro_video/src/
cd ~/aae451_work/intro_video/src
PYTHONDONTWRITEBYTECODE=1 manim render -r 960,540 --fps 30 --media_dir ~/aae451_work/intro_video/media -o draft intro_video.py CourseIntro
```

Needs Manim Community 0.18 (with LaTeX) and ffmpeg; on the instructor's computer both are in `/opt/homebrew/bin`.

## Rules

- What moves obeys the equation on screen, and the script asserts it.
- Every drawing is built at its final size and stays inside its box. Nothing moves after the title sets:
  the last frame is the poster.
- Gold, aged gold and gray on black; white only for the one thing the equation is about.
- No numbers, no date, no assignment, and nothing of any team's design.
- After the scene changes: run `render.sh`, look at the frames and the poster, update the caption under
  the video on `notes/index.md` (it is the text description of the silent video) if what it shows has
  changed, and run the book's build check.
- Manim 0.18 traps are listed at the top of `intro_video.py`.
