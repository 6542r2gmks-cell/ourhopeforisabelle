# Maintaining Our Hope for Isabelle

Read the current README, recent commits and outstanding changes before editing. For editorial work, consult the owners’ private project handoff if available. Keep personal notes, unpublished material, credentials and private source documents out of this public repository. Ask the owners before attributing unverified words to anyone.

Preserve the existing entry points, optional disclosures, approved artwork, source labels and language options. Check the matching guide in both languages. Keep worksheet input on the device and exclude both worksheets from analytics and form submission. Restrict print controls to appointment questions and worksheets. Review copy changes manually.

## Editing and release

1. Read the current source and generated page together. `build.py` assembles pages and metadata. `companion.py` and `ministry.py` add and extend sections. Search all three before editing. `spanish.txt` and `spanish.py` supply the Spanish editions. `discovery.py` exports English guides. Edit assets such as `docs/style.css` and `docs/tools.js` directly. Rebuild after asset edits because references include version hashes.
2. Run `python3 build.py` with SITE_URL unset, then `python3 check.py`. Review the diff, including generated Markdown, sitemap and both languages. Commit source and outputs together. Never stage unrelated work. Do not edit generated HTML alone.
3. Run `python3 layout_check.py` in a Chrome environment or verify the corresponding GitHub run. Check 320, 390 and 1280 px, portrait visibility, language switching, all eight worksheet fields and print output. Run `python3 resource_links.py` for destination changes. Investigate warnings before removing a working resource.
4. The baseline is 32 English and 32 Spanish pages, 32 English guide exports and six book destinations. New guides need both editions, relevant directory entries, metadata, sitemap coverage and tests. Update count checks intentionally. Recheck that the homepage and pregnancy pages still lead to appropriate next steps.
5. GitHub Pages automatically publishes `main` from `/docs`. For a release verify the expected repository and current head. Use a normal fast-forward update. Never force-push. Check [Actions](https://github.com/6542r2gmks-cell/ourhopeforisabelle/actions) for Pages, family resource checks, IndexNow and public delivery. A documentation-only change does not need an indexing submission.
6. Verify changed live URLs after publishing. If a release breaks access, revert only the responsible changes, rebuild, and check again. Keep site availability and privacy ahead of optional features. Report what was changed, verified and still uncertain.

## Operational baseline

The primary host is [ourhopeforisabelle.com](https://ourhopeforisabelle.com/). Namecheap is the registrar. Cloudflare is authoritative DNS and proxies the four GitHub Pages A records and www CNAME with Full (strict) TLS. GitHub Pages enforces HTTPS. Keep `docs/CNAME`, certificate validation, browser security headers and the www redirect intact. Verify live settings before changes. Leave mail and verification records alone. The owners reported Google Search Console and Bing Webmaster Tools active.

Keep the public sitemap, robots.txt, canonical URLs, reciprocal language links, structured data and llms.txt consistent. IndexNow verifies live page bytes before submitting changed URLs. Acceptance does not guarantee indexing. Cloudflare Web Analytics is included manually on eligible pages. Avoid duplicate automatic injection.

The Cloudflare Worker `isabelle-guide-discovery` serves only `/ai/*` and `/.well-known/api-catalog`. Its source is `guide-worker.mjs`. Editing the file in GitHub does not deploy the Worker. Ordinary content edits flow through the Pages exports without a Worker code change. Verify the [catalog](https://ourhopeforisabelle.com/ai/guides), [sample guide](https://ourhopeforisabelle.com/ai/guides/expecting-together), OpenAPI description and source links. Keep normal visits independent of the Worker. Never put private tokens in the repository.

The checks compare a temporary clean build to the committed files and flag changes to navigation, privacy and print controls. Review editorial meaning by hand. Run checks before publishing because a direct push to main can go live before checks finish.

Contact pages link to a bilingual Google Form for general questions and bulk inquiries. Keep only the public responder URL in build.py. Never include private addresses, editor links or responses. Keep summary sharing off and verify access without signing in. Email replies require a separate sending address to preserve owner privacy.
