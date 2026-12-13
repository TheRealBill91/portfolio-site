# Computer room artwork

[Issue #6](https://github.com/TheRealBill91/portfolio-site/issues/6) · Phase 2 of the computer room redesign

The desktop composition shows the full oak desk, leafy window, two monitors, open journal, lamp, sleeping cat and the retro computer on the shelf. The portrait composition brings the journal and one monitor into reach together, with the lamp and leafy window on the left. Both leave the wall free for HTML copy and controls. Each day/night pair uses one room drawing.

## Object positions

Coordinates are measured from the top left of the rendered artwork. Scale them against the actual image box. Use the portrait coordinates whenever the portrait source is selected. The phone bounds for the monitor and journal are each larger than 44 × 44 CSS pixels at the design size, with 27 px of vertical clearance between them.

| Object | Desktop at 1512 × 982 | Phone at 402 × 874 |
| --- | --- | --- |
| Open journal · `#about` | x 320–593, y 690–789 | x 43–190, y 616–679 |
| Work monitor · `#experience` | x 838–1137, y 476–652 | x 161–377, y 475–589 |
| Lamp shade | center (443, 534) | center (114, 520) |
| Sleeping cat | center (138, 790) | center (54, 737) |
| Hanging leaf tip | pivot near (302, 320) | pivot near (48, 190) |
| Retro computer | center (1447, 230) | Outside the frame |

## Source and export

The editable inputs are [desktop.png](source/desktop.png), [phone.png](source/phone.png), and the mask and lighting definitions in [export.py](../../scripts/computer-room/export.py). The [ImageGen prompts](source/prompts.md) record how the base plates were created.

From the repository root, run the following with Python 3, Pillow with WebP support, and NumPy.

```sh
python3 scripts/computer-room/export.py
python3 scripts/computer-room/export.py --layers /tmp/computer-room-layers
```

The first command writes the compressed views to `public/computer-room/` and reports their dimensions and file sizes. The second additionally writes full-canvas PNG layers at 1512 × 982 and 804 × 1748. All PNGs start at (0, 0). Stack them in the order below, using normal alpha compositing.

| Bottom to top | Files | Purpose |
| --- | --- | --- |
| Room | `room.png` | Bare plate with the small areas behind the cat and leaf tip filled |
| Moving details | `cat.png`, `leaves.png` | Resting sprites isolated from the room for future motion |
| Day lighting | `day-ambient.png`, `day-window.png` | Cool ambient fill and window spill |
| Night lighting | `night-ambient.png`, `night-window.png`, `night-screens.png`, `night-lamp.png` | Navy ambient shade, blue window and screen light, and a warm journal pool |

Stack one lighting state at a time. The night lamp can be hidden independently. The cat and leaf tip include a small margin of neighboring pixels for subtle motion around their resting poses.

## Compressed assets

Sizes are in KiB, rounded to one decimal.

| Layout | Export size | Day | Night |
| --- | ---: | ---: | ---: |
| Desktop | 756 × 491 | 106.0 | 38.2 |
| Desktop | 1512 × 982 | 345.3 | 113.3 |
| Phone | 402 × 874 | 68.6 | 22.7 |
| Phone | 804 × 1748 | 231.5 | 68.3 |

[Room.astro](../../src/components/Room.astro) selects the active theme and resolution with CSS so changing the theme updates the room in the same paint. Below 700 CSS pixels it uses the portrait composition. At 1× it uses the smaller export when the rendered width fits. The navigation box reserves the artwork’s aspect ratio and positions the object links as percentages of that same box. On short phones the foreground below the journal can be cropped. At large text sizes the labels sit directly on the objects when there is too little space for arrows.

## Artwork review

Reviewed all four browser captures at 1512 × 982 and 402 × 874 CSS pixels in headless Chrome. The journal edges, monitor frames and desk lines stay aligned through both lighting states. The phone requested only its 402 px portrait at 1× and its 804 px portrait at 3×. The desktop used the 1512 px asset at 1× and 2×. The largest files retain the source detail, with the browser scaling them for higher-density displays. These checks used a standalone picture preview at the device viewport sizes.

## Room interactions (#10)

The vine and the cat’s flank reuse small, feathered regions of the current WebP in
[Room.astro](../../src/components/Room.astro). Keep their positions in sync with
the button bounds in [RoomDetails.astro](../../src/components/RoomDetails.astro).
The lamp starts on in both themes. Daylight adds a warm CSS glow. At night the
exporter’s `*-lamp-off.webp` overlays restore the pixels beneath the lamp layer
when the light is off. The shelf computer is only present in the wide composition.

To review, tap the cat and lamp at 402 × 874, then try all three objects by
pointer and keyboard at 1512 × 982. Check that changing the theme preserves the
lamp setting and that the journal and monitor still navigate. Pause and resume
the room, scroll past it, and switch tabs. Reduced motion should leave the room
still and all three objects usable without transitions.

Room sounds start muted on each page load. Enable the speaker in the header to
hear the lamp latch and the retro computer’s power switch. Waking the cat plays a
single short purr. Muting or putting the cat back to sleep stops it. Ambient
motion stays silent. Check that pointer hover leaves the artwork clear and Tab shows focus.

The journal wrapper uses the full artwork coordinates for its CSS clip path.
Trace the rear lamp arm, hinge and speaker when changing the illustration.
The clip widens below the paper so the whole journal remains interactive.
Where there is too little space between props, the label moves onto the book.

A green leaf and an amber leaf take turns drifting from the hanging vine about
ten seconds apart. They follow the same pause and reduced-motion settings as
the vine and cat. Check the live page to see them move.
