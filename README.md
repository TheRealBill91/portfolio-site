# billycummings.com

Single-page personal site built with [Astro](https://astro.build) and Tailwind CSS, deployed to Cloudflare.

- Content: `src/data/profile.ts`
- [Computer room design notes and layout sketches](docs/computer-room/README.md)
- Page: `src/pages/index.astro` (fonts: Geist, Geist Mono)
- Styles & color tokens: `src/styles/global.css`
- Brand assets: `public/favicon.svg` supplies the header and both templates in `scripts/og/`. Run `npm run og` to refresh the social preview, PNG favicon and Apple touch icon. Bump the changed asset versions in `index.astro` and `SiteIcons.astro`.

```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # type-checks, then outputs static files to dist/
```

Deploy: connect this repo in Cloudflare (Workers & Pages) with build command `npm run build` and output `dist`, or run `npx wrangler deploy` after building.

## Staging

Run `npm run deploy:staging` with Wrangler authenticated to build the current working tree and publish it to [the staging Worker](https://portfolio-site-staging.bc35786.workers.dev). This is a manual deployment. The URL is public, and the hostname-specific rule in `public/_headers` asks crawlers to skip it.

The staging command uses `wrangler.staging.jsonc`. A plain `npx wrangler deploy` uses the production domains in `wrangler.jsonc`.
