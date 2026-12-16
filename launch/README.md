# Launch checklist (SEO)

The site is a prototype: every page is `noindex` and robots.txt asks AI crawlers to stay away, so it can't compete
with www.lepide.com. On launch day, when it replaces the live site:

1. **Redirects first.** Install one of these on the www.lepide.com server, so every old URL answers with a 301 to its
   new page (rankings and backlinks carry over):
   - `redirects.htaccess` (Apache), `redirects-nginx.conf` (nginx) or `vercel-redirects.json` (Vercel; merge into
     `vercel.json`, and handle the few `?query` URLs from `redirects.csv` on the server)
   - `redirects.csv` is the master list (1,629 redirects) to review.
2. **Keep these live as they are:** the PDFs and the knowledgebase / documentation center listed in `not-mapped.txt`.
3. **Switch on indexing:** `python -I tools/launch_seo.py . --apply` removes `noindex`, adds canonical tags and
   Organization structured data, and writes `sitemap.xml` and a production `robots.txt`. Decide first whether AI
   crawlers (GPTBot, ClaudeBot, PerplexityBot…) should be allowed: the production robots.txt allows everyone.
4. **Submit** `https://www.lepide.com/sitemap.xml` in Google Search Console and Bing Webmaster Tools, then watch the
   Coverage report for 404s over the first weeks.

Rebuild the redirect list after URL changes: `python -I tools/build_redirects.py .` (uses `audit/map.json`).
