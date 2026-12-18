# mitivox.com

Static site for the Mitivox sleep sounds app. Cloudflare Pages publishes `main` to https://www.mitivox.com/.

## Search and AI visibility

- Every page has a canonical URL, a description, share tags (Open Graph and Twitter) and `images/share.png` (1200x630).
- Structured data (schema.org): `MobileApplication` with price and offers, `Organization` and `WebSite` on the home page; `FAQPage` on Support, built from the visible questions; breadcrumbs on the other pages. If a FAQ answer changes on the page, change it in the JSON-LD block in the `<head>` of `support.html` too.
- `robots.txt` welcomes search engines and AI crawlers. `sitemap.xml` lists every page; update `lastmod` when a page changes.
- `llms.txt` is a plain summary of the app for AI assistants. Keep its price, sound count and features in step with the site.
- `404.html` makes unknown addresses return a real 404 instead of the home page.
- Links use clean addresses (`/privacy`, not `privacy.html`), which is how Cloudflare Pages serves them.

## Email address (owner's rule, 18 Dec 2026)

- Never write the email address or a `mailto:` link in a page, structured data or `llms.txt`. Link to `/contact` instead.
- `contact.html` shows the address only after a button press; `js/contact.js` puts it together in the browser. The page is `noindex`, blocked in `robots.txt` and left out of `sitemap.xml`.

## After a change

1. Push to `main` and wait for Cloudflare to deploy.
2. Run `python3 indexnow.py` to tell Bing (and other IndexNow engines) the pages changed. The key file is the 32-character `.txt` in the root; don't delete it.
