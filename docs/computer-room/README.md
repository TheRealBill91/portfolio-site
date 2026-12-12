# Bill’s computer room

[Issue #5](https://github.com/TheRealBill91/portfolio-site/issues/5) · Homepage design, phase 1 of 8

Open with a personal greeting. Give visitors two equally visible ways to keep reading. Save job titles for the work section and leave project listings off the homepage.

> **Hey, I’m Bill.**
> I’m into computers, AI, and figuring out how things work.

The greeting, introduction, destination labels and links live in [profile.ts](../../src/data/profile.ts). The [room component](../../src/components/Room.astro) positions the links and their labels over the journal and monitor (#7). See the [artwork guide](artwork.md) for the exported day and night views, layer sources and measured positions.

## Reference

![Original mockup with a sunlit study on desktop and the same desk lit by a lamp on a phone at night](reference.png)

Draw the room in detailed pixel art. Keep hard pixel edges on leaves, book spines, wood grain and monitor reflections. Save the broad, quiet wall for the greeting. Use expressive brush lettering with a rising underline for the heading, and a readable sans serif such as Geist for the introduction and labels. Set the words as HTML so they remain selectable. Leave all lettering, arrows and controls out of art exports.

- **Day** — Blue light from the left window falls across warm oak. Natural greens frame the wall. Use deep navy lettering on pale blue.
- **Night** — Keep the same camera and silhouettes. Use an ink navy wall, warm cream lettering, a small amber pool of lamplight over the journal and cool monitor light. Keep the paper labels legible in both themes.
- **Setting** — The sleeping cat, retro computer, plants, books and other props are fictional. They imply nothing about Bill’s pets, possessions or interests. Omit the city skyline and pink sunset.

## Layout studies

![Day and night sketches for a 14-inch MacBook Pro and portrait iPhone 17. A solid box marks controls, a dashed box marks text and paper tags identify the two interactive objects.](layouts.svg)

[Open the four sketches at full size](layouts.svg). These are composition guides. Use the reference above for brushwork and pixel detail. Measurements below are CSS pixels from the top left of each canvas, before safe-area adjustments. The canvases are design targets. Browser chrome can reduce the available height.

| Reserved area | 14-inch MacBook Pro · 1512 × 982 | iPhone 17 portrait · 402 × 874 |
| --- | --- | --- |
| Controls · solid outline | x 396–1116, y 22–90. BC, About me, My work, LinkedIn, theme | x 16–386, y 16–72. BC, LinkedIn, theme |
| Text · dashed outline | x 380–1132, y 126–398. One-line heading, two lines of body copy | x 44–358, y 120–346. Break before “Bill.” and let the intro wrap |
| Artwork | Window at left, shelves at right. Keep the central area below y 420 for the desk scene | Recompose below y 390. Retain the lamp, one monitor and the open journal. Trim shelves and side props first |
| About me · open journal | Center near (486, 791) | Center near (116, 693) |
| My work · monitor | Right screen near (1074, 600) | Single screen near (260, 533) |

## Navigation and accessibility

- The journal links to `#about`. The monitor links to `#experience`. Give each object and its visible paper label one shared anchor and focus stop. Keep tap targets at least 44 × 44 CSS pixels, with clear focus rings. Show labels without hover. Keep both sections reachable by scrolling with JavaScript disabled.
- Keep the BC home link, LinkedIn and the theme button above the scene and inside safe areas. Give the theme button an accessible name indicating the action. Include direct section links in the wide header. Remove those duplicates first as space tightens.
- Scale hit areas with the artwork they belong to. Switch to the portrait composition before either object gets cropped. Use identical geometry for day and night. The SVG reuses each drawing with a second palette.
- **Larger text** — Test at 200%. Let the header wrap and the wall grow vertically. Move the desk down in normal flow and allow scrolling. If labels would collide, place the same links in a wrapping row above the desk. Never shrink the introduction to force a one-screen fit.
- **Reduced motion** — With `prefers-reduced-motion: reduce`, change lighting immediately, disable ambient motion, parallax, reveals and smooth scrolling, and preserve focus. Both destinations must work in a still room.
