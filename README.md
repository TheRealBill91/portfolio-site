# billycummings.com

Single-page personal site built with [Astro](https://astro.build) and Tailwind CSS, deployed to Cloudflare.

- Content: `src/data/profile.ts`
- [Computer room design notes and layout sketches](docs/computer-room/README.md)
- Pages: `src/pages/index.astro` and `src/pages/404.astro` share the interactive room and Geist typography. Caveat is used for the desk notes, section headings and 404.
- Styles & color tokens: `src/styles/global.css`

```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # type-checks, then outputs static files to dist/
```

## Artwork and sharing

The exported artwork is checked in. After changing the [room sources or lighting](docs/computer-room/artwork.md), run `python3 scripts/computer-room/export.py` with NumPy and a WebP-enabled Pillow installation. Review both desktop and phone compositions in daylight and at night.

The homepage greeting uses [Room Brush](scripts/computer-room/greeting.py), custom lettering for this site (all rights reserved, no third-party font license). It includes just the characters in the greeting. If the copy changes, add any missing glyphs to the script, rebuild `public/fonts/room-brush.woff2` with `python3 scripts/computer-room/greeting.py` (requires fonttools and brotli), and check both line breaks and underline clearance.

Edit the BC keycap on the 16 × 16 grid in `public/favicon.svg`. The header and both HTML templates in `scripts/og/` use this file. The share card also uses the exported desktop day scene and the local Caveat font.

1. After installing npm dependencies, run `npm run og` when the logo, share artwork or templates change. The script finds Chrome or Edge on macOS. Elsewhere set `BROWSER` to the browser executable.
2. Check `public/og.png` (1200 × 630), `favicon.png` (32 × 32) and `apple-touch-icon.png` (180 × 180). Check the SVG at 16 px on light and dark backgrounds.
3. Bump changed icon URLs in `src/components/SiteHead.astro` and the header in `src/components/Room.astro`. Update the share image version and description in `src/pages/index.astro`. Keep Bill Cummings in the title and card.
4. Run `npm run build` and `npm run preview`. Check the homepage, a missing path, Back home and the generated files in `dist/`.

## Staging

Run `npm run deploy:staging` with Wrangler authenticated to build the current working tree and publish it to [the staging Worker](https://portfolio-site-staging.bc35786.workers.dev). This is a manual deployment. The URL is public, and the hostname-specific rule in `public/_headers` asks crawlers to skip it.

Check the feature branch and working tree first. Each staging deploy replaces the shared preview. Verify it and get Bill’s explicit approval before merging or deploying to production. The staging command uses `wrangler.staging.jsonc`. A plain `npx wrangler deploy` uses the production domains in `wrangler.jsonc`.

## Issue #12 release check

The build and staging review passed. The full name and logo stayed in frame at 320 and 370 px wide and in simulated square and 4:5 center crops. In WebKit, the homepage and a nested missing URL rendered in both themes at 402 × 874 and 1512 × 982. The missing URL returned HTTP 404 and Back home opened the homepage. Staging served all four versioned brand assets byte-for-byte as built. The Open Graph and Twitter tags share the same absolute image URL and alt text.

These were emulated layouts. Physical device checks and live social app previews remain unverified. The canonical and sharing URLs point to production, so confirm the new card there after an approved release.
