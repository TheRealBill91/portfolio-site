# Portfolio deployment

Until [#17](https://github.com/TheRealBill91/portfolio-site/issues/17) automates deployments, use the shared [Cloudflare preview](https://portfolio-site-staging.bc35786.workers.dev) for feature review.

- Check the working tree before publishing. Run `npm run deploy:staging` from the feature branch. It checks and builds the site, then publishes the working tree using `wrangler.staging.jsonc`. Each deployment replaces the previous preview.
- Verify the change at the preview URL and share it with Bill. Wait for explicit approval before merging to main or deploying to production. Plain `wrangler deploy` targets production.
- When implementing #17, replace these manual steps with the verified GitHub Actions workflow and keep the approval requirement.
