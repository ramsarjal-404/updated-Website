# Lepide home page concept

A single-page redesign concept for the lepide.com home page, built around a "scattered → secured" particle story that runs as you scroll.

Open `index.html` in a browser, or serve the folder (for example `python3 -m http.server`) and visit it.

- No build step: one HTML file with inline CSS and JS, plus customer headshots in `assets/testimonials/`.
- The particle field uses WebGL2; without it the page falls back to static icons.
- Motion respects `prefers-reduced-motion`.
- Product views, numbers and some names in the mock dashboards are illustrative data.
- Logos, platform icons and screenshots are loaded from lepide.com; the third-party marks in `assets/platforms/` (AWS, Azure, Google Cloud, Teams, OneDrive, Box, Salesforce, VMware, Linux, Oracle, ChatGPT, Claude, Gemini, Meta) are the official logos from the Iconify "logos" set.
- The story follows the deck and the homepage review: hero (one shield-with-AI particle image) → AI risks → the two sides of AI security (get AI ready, use AI securely) → the platform as a data-flow diagram (the six connected capabilities: Identify, Auditor, Trust, Protect, Detect, AI Shield) → coverage → case studies → AI readiness check → demo. The pre-AI-era version is kept as `index.backup-before-ai-era.html`.
- The platform diagram is the "Getting started" diagram from Lepide website concept 1, recoloured for the dark band: its GSAP motion is rebuilt with the Web Animations API, real platform logos ride in with the raw audit data, and the fan lines are strings of the page's particle field.

## Lepide Auditor page

`lepide-auditor.html` is the Lepide Auditor product page. Serve the folder to view it, because the images and scripts load by relative path.

- `assets/site.css` and `assets/site.js` hold the shared tokens, header, mega-menus and footer for inner pages. The homepage still has its own inline copy.
- `assets/auditor.css` and `assets/auditor.js` hold this page. The `.cx` classes recreate the product in the Lepide console design system's look, using its tokens scoped to `.cx` and Manrope.
- Names and report columns follow the live page's screenshots. The rest of the product data, including lockout causes and report dates, is illustrative.

## Site menu

`assets/nav.css` and `assets/nav.js` hold the menu used by the homepage and the Lepide Auditor page. It is one floating bar with a single panel that reshapes to fit each menu, and a drawer at 1120px and below. The markup is repeated in each page's `<header class="nv">`, so a menu change means editing both pages.

- Book a demo stays in the bar at every width. Below 1120px it sits beside Menu, and stays there while the drawer is open.
- Support and Contact sit beside Book a demo from 1240px up, and as two buttons at the top of the phone drawer.
- Search sits in the bar (a magnifier below 1240px, or press /) and opens a panel of live results under it. The phone drawer starts with a search field that opens search.html.
- The "Evaluate Lepide" row in the Platform menu reads Book a demo, Try the live demo, Start a free trial, Get pricing.
- The open drawer works like a dialog: the page behind is inert, focus moves to its first link, Tab stays in the header, and closing it with the button or Escape returns focus to the button.
- Each page marks its own menu and footer links as the current page (`aria-current`). The builders set this per page.
- The Resources menu card and the footer line show the next live session. The schedule is at the end of `assets/nav.js`: add a session there when it is announced. A session drops off once it has ended; with none left, both point to the recordings. The page HTML carries the first session, for visitors without JavaScript.

## Lepide Detect page

`lepide-detect.html` is the Lepide Detect product page. It uses the Auditor page's styles (`assets/auditor.css`) plus `assets/detect.css` and `assets/detect.js`. Its copy follows the live Detect page. The alert feed, anomaly analysis, threat model switches and workflow test are working demos with illustrative data.

## Lepide Trust, Identify, Protect and AI pages

`lepide-trust.html`, `lepide-identify.html`, `lepide-protect.html` and `lepide-ai.html` follow the Auditor and Detect pages' design. Their copy follows the live pages. They use `assets/auditor.css` and `assets/detect.css`, plus the shared `assets/suite.css` and `assets/suite.js`. Each demo in `suite.js` runs only when its panel is on the page, and all data is illustrative. Every product link on the site now points to these local pages.

## Platform overview page

`lepide-platform.html` is the Lepide Data Security Platform overview, in the same design as the product pages, with the live page's copy and FAQ. It uses `assets/auditor.css`, `assets/detect.css` and `assets/suite.css`, plus `assets/platform.css` and `assets/platform.js`. Its interactive parts are the hero platform map, the scroll-driven capability explorer, the consolidation animation, the testimonial spotlight and the FAQ accordion. Every "Platform overview" link on the site now opens this page.

## Book a demo page

`lepide-demo.html` is the demo request page, with the live page's copy and form fields. It uses `assets/demo.css` and `assets/demo.js`. The form has two steps (about you, then your company). It fills in the company from the work email and the country from the browser, filters the country list as you type, shows the dialling code, validates as you type and ends on a confirmation. It is a concept: it sends nothing anywhere. Every "Book a demo" and "Request a demo" link on the site now opens this page.

## Pricing page

`lepide-pricing.html` is the pricing page, with the live page's copy, FAQ, packages and Gartner review. It reuses the Book a demo form (`assets/demo.css`, `assets/demo.js`) plus `assets/pricing.css` and `assets/pricing.js`. Picking platforms updates the Core, Plus and Advanced cards, and "Let's talk pricing" carries the package and platforms up to the form. Every Pricing and "Get a custom quote" link now opens this page.

The coverage pages are `active-directory-auditing.html`, `entra-id-auditing.html`, `exchange-auditing.html`, `file-server-auditing.html`, `microsoft-365-auditing.html`, `sharepoint-auditing.html`, `sql-server-auditing.html`, `nutanix-auditing.html` and `nasuni-auditing.html`. They share one template (`assets/coverage.css`, `assets/coverage.js`) and keep each live page's copy. Each page can have a capabilities grid, "what we audit" tabs with small working consoles (a live change feed, a state report with a date slider, a lockout you can unlock, a side-by-side comparison), numbered "how we help" cards, the dark "level up" cards, all coverage, free tools, research, the FAQ and related links. A page shows only the sections its live page has. The console and dashboard data is illustrative. Every link to these live pages now opens the local page.

The Solutions pages are `data-access-governance.html`, `detect-and-prevent-insider-threats.html`, `ransomware-protection-solution.html`, `active-directory-security-tool.html` and `microsoft-365-copilot-security.html`, plus `compare.html`. They share one template (`assets/solutions.css`, `assets/solutions.js`, built on the coverage parts) and keep each live page's copy. The hero shows a risk score that falls as findings are fixed. The "how Lepide helps" steps scroll beside a sticky console that follows the step in view: a change feed, a permission map, a least-privilege fix you can apply, a threat model response, a report table, an activity chart, a Copilot conversation, an incident report. On phones each console sits under its step. Compare rolls through the ten "Lepide vs" names. The console and score data is illustrative. Every link to these live pages now opens the local page.

## Company, partner and legal pages

`platforms.html`, `use-cases.html`, `contact-us.html`, `support.html`, `careers.html`, `partners.html`, `become-a-partner.html`, `find-a-partner.html`, `register-a-deal.html` and `privacy-policy.html` replace the live pages that the menu and footer used to open. They share `assets/company.css` and `assets/company.js`, and keep each live page's copy. Every link to these live pages now opens the local page, except in `index.backup-before-ai-era.html`, which is left as it was.

- Platforms and Use cases group their links under a sticky bar that follows the section in view, with a type-to-filter search. Links open the local page where one exists, otherwise the live page.
- Contact us, Become a partner and Register a deal have the live forms' fields, styled like the Book a demo form (`assets/demo.css`). They validate as you type, fill in the country from the browser and end on a confirmation. They send nothing anywhere.
- Contact us and Support show the support lines and each office's local time. The "Desk open now" status assumes the 24x5 desk runs Monday to Friday, UK time.
- Careers filters the open roles by team and shows each location's local time. "View Details" opens the live job page.
- Find a partner reads `assets/partners-data.js`, taken from the live partner locator. The live country list does not load, so each partner's country comes from its address. Logos load from lepide.com.
- The privacy policy is the live text, with a table of contents that follows your place.
- `assets/countries.js` holds the live country list for the forms.

## Detail pages

493 detail pages are generated from the live pages' content into shared templates. They use `assets/detail.css` and `assets/detail.js`. Every link to these live pages now opens the local page, except in `index.backup-before-ai-era.html`.

| Template | Pages | Files |
|---|---|---|
| Article | How-to guides, cyber learning, blog posts, news, the research report | `how-to-*.html`, `cyber-learning-*.html`, `blog-*.html`, `news-*.html`, `research-*.html` |
| Resource download | Whitepapers, eBooks, policy templates | `whitepaper-*.html`, `ebook-*.html`, `policy-template-*.html` |
| Case study | Customer stories | `case-study-*.html` |
| Product page | Auditor features and platforms, platform features, "Lepide vs" comparisons, Data Classification and DSAR, Change Reporter variants, the Technology industry | named after the live page, for example `dspm.html`, `lepide-vs-varonis.html`, `group-policy-auditing.html` |

- Articles have a table of contents that follows your place, a copy button on code, screenshots that open larger, an FAQ accordion where the live post has one, and three related cards copied from the listing page.
- The research report joins the live report's seven chapter pages into one page.
- News stories without a photo get an illustration from `tools/news_art.py`, on the News page and as the article's lead image. They cover the PHP vulnerability statement, the 2026 research report and the Lepide AI launch.
- Resource pages put the summary and download form on the left. The listing page's book cover sits on its own on the right, stays in view as you scroll, and opens when you hover over it. Two whitepapers are full articles on the live site, so they use the article layout. The forms send nothing anywhere.
- Case studies show the customer facts beside the story, the customer quote and the outcomes as cards.
- Product pages use the coverage pages' hero, cards, FAQ and "All coverage" list. Comparison tables highlight the Lepide column.
- Product pages use no screenshots from the live site. `tools/visuals.py` designs each visual in the Lepide console style instead. The hero is a dashboard for the page's platform, with a recent change and a live alert. Each feature row gets a matching panel, such as a change log, live alerts, effective permissions, classified files, user accounts, compliance reports, a restore wizard, server health, a session player, an automated response or a Lepide AI answer. Card icons come from the site's icon set. All names, paths and numbers in the visuals are illustrative.
- Articles use none of the live site's infographics, diagrams or decorative graphics. Each of the 87 was transcribed into `tools/infographics.json` and is redrawn by `tools/infographics.py` as HTML and inline SVG in the site theme (styles in `assets/infographics.css`). The layouts are card grids, numbered steps and timelines, hub diagrams, side-by-side comparisons, flowcharts, statistic cards with charts, hierarchies, and report mock-ups in a Lepide window. Lepide's report mock-ups keep their columns and rows. The graphics are real text, so they stay sharp, readable at phone width and searchable.
- The live site's in-article resource promos become a card with the resource's own book cover. Video thumbnails become title cards that open the video on YouTube, the two ad banners become call-to-action cards, and table check marks are drawn as icons. When an article's lead image is one of the redesigned infographics, it is left out, because the body has the new version.
- Blog, Cyber Learning and News covers that were title cards on the live site (a title on a blue banner with a "Read blog" button), and covers that were one of the redesigned infographics, are drawn in code by `tools/covers.py`. The scenes are in `tools/cover_art.py` and the styles in `assets/covers.css`. Every cover is its own drawing in one of two looks. Threat posts get Radar: midnight scopes, infection maps, phishing hooks, traffic floods, kill chains. The others get Blueprint: grid-paper drawings of AD forests, ACL trees, Kerberos ticket flows, checklists, databases, cloud tenants and more. There are 33 scenes with 3 layouts each. `tools/cover-plan.json` gives each of the 139 posts a scene and layout that fit its title. A layout drawn a second time is seen from another angle, so no two covers are the same. Labels come from the post itself: acronyms, event IDs, list numbers and the terms of "X vs Y" titles. Article leads show the title; listing and related-post cards show only the art. `tools/cover-sources.json` lists the live images that were title cards; cover photos stay as they are. `python3 tools/covers.py plan .` plans the scenes again, and `python3 tools/covers.py patch .` redraws the covers on blog.html, cyber-learning.html and news.html. `cover-overview.jpg` shows all of them.
- Lepide product screenshots in blog posts come from the new Lepide console (https://lepide-neew-uii.vercel.app). The 25 old ones were replaced by 18 screens of the matching report, dashboard or Lepide AI page, in `assets/screens/` (1600px WebP). The sidebar is collapsed so the data has room. Where the old report is not available in the new console, the nearest screen is used. All Group Changes and Admin Group Changes become All Object Changes filtered to groups and to admin groups. User/Computer Status Change becomes User Modifications. Permissions by SharePoint Object becomes Permissions By Object. Group Policy Comparison becomes Group Policy Object Changes. `tools/product_screens.py` maps each old image to its screen and alt text. `tools/capture-screens.js` with `tools/screens-jobs.json` takes the screenshots again; it needs `puppeteer-core` and Google Chrome.
- Screenshots of other vendors' products (BigID, Cyera, Tanium, Varonis and Sentra, in the platform comparison post) stay as they are, because redrawing them in Lepide's style would misrepresent them.
- Other real screenshots stay as they are: Windows, Microsoft Purview and SharePoint screens, and the how-to steps. Article photos, case study banners, author photos and customer logos also still load from lepide.com.
- A second batch adds 82 pages that the imported content linked to: more blog posts and how-to guides, six Auditor and platform pages, Active Directory Self Service, the Data Access Governance whitepaper, the four job pages and the deal registration terms.
- Job pages (`careers-*.html`) show the role, its details and local time beside the description, and an application form that sends nothing anywhere. The deal registration terms (`deal-register-terms-and-conditions.html`) use the privacy policy's layout.
- A resource that is missing from its listing page gets a book cover generated in the listing's style.
- A third batch adds 71 more: blog posts, how-to guides, the three Active Directory Self Service feature pages (`active-directory-self-service-*.html`), SIEM integrations and Microsoft 365 reporting. Links to the live careers application form now open the form on the job page.
- Four more rounds add 120 pages: every blog post and how-to guide that the imported content linked to, followed until no new ones appeared. These are in `tools/detail-pages-4.txt` to `tools/detail-pages-7.txt`.
- Three pages (one blog post and two how-to guides) came back empty on the first download and were built once a later download had their article. The only links that still open lepide.com are PDF downloads, the documentation center, and the full-size versions of some how-to screenshots.

`tools/build_company.py`, `tools/build_detail.py`, `tools/visuals.py`, `tools/infographics.py` (with `tools/ig_icons.py`) and `tools/covers.py` generated the company and detail pages from saved copies of the live pages. `tools/detail-pages.txt` and `tools/detail-pages-2.txt` to `tools/detail-pages-7.txt` list the live paths. The builder reads a batch list named `todo<N>.txt` from the folder of saved pages. The detail builder needs Beautiful Soup (`pip install beautifulsoup4`).

## Free tool downloads

Every "Download free tool" button on the six free tool pages, and the Download buttons on the three Change Reporter pages, opens the download panel at `#GetFreeware` at the end of the page. The live site emails the download link after a form, so the panel asks for name, business email and company, then shows "Check your inbox" with the address it would send to. It sends nothing anywhere. The panel is in `assets/ft-get.js` and the end of `assets/freeware.css`.

## Error page and forms

- `404.html` is the page a host serves for an address that does not exist. It has a search box. `tools/build_404.py` builds it from the About page's header and footer (styles in `assets/notfound.css`). It sets `<base href="/">`, so it assumes the site is served from the domain root. The local preview server does not serve it for missing pages; open `/404.html` to see it.
- Form errors name the field and say how to fix it. When a form is sent with errors, a summary above the fields (or above the step's button on Book a demo) lists them and is read out by screen readers. Long messages wrap instead of being cut off. The newsletter field has a visible label and checks the address before confirming.
- Footer text and the listing tab counts meet 4.5:1 contrast.
- Past live session pages no longer ask people to register or to "join us"; they invite them to watch the recording.

## Finding content

- blog.html and how-to.html list every post and guide (258 and 74) under "All posts" and "All guides": compact rows with search across all of them, topic tabs with true counts, sorting and numbered pages of 20. The search, topic, sort and page are kept in the address (for example `blog.html?q=phishing`), so a search can be linked. Without JavaScript every row is simply listed. The blog keeps its lead post and the six latest posts as cards above the index.
- The live site gives a topic only to the posts on its listing page. The others get one of the same topics from their titles (`RULES` in `tools/build_index.py`). `tools/listing-topics-blog.json` and `tools/listing-topics-how-to.json` keep the live topics, and `tools/listing-cards-blog.html` and `tools/listing-cards-how-to.html` keep the original listing cards, which the detail builder still reads for topic chips and related posts.
- Site search covers all 640 pages. `assets/idx-site.js` holds each page's title, type, summary and date; `assets/site-search.js` runs the header panel and search.html (results grouped by type, 20 to a page). Every word has to match the start of a word, titles count most, and a few abbreviations match their full words (AD, GPO, M365, DLP and others). The panel loads the first time search is used.
- Run `python3 -I tools/build_index.py .` after adding or changing pages: it rewrites the search index, both indexes and search.html.

## Demos (no free trial)

- Lepide no longer offers a free trial (review, 30 Nov 2026). The trial page and every link to it are gone. `tools/ctas.py` removes any trial link on every page a builder writes, so rebuilt pages stay trial-free even where a builder's own template still mentions it. Wording about trials inside article copy (blog, how-to, news) is the live site's text and was left for the content team.
- Calls to action use three labels everywhere: Book a demo, Try the live demo and Get pricing. `tools/ctas.py` sets them; both builders run it on every page they write, and `python3 -I tools/ctas.py .` applies it to every page once.
- Book a demo (lepide-demo.html) says what the demo is next to the form, makes phone optional, and after the form lets you pick a day and time in your own time zone (`assets/demo-calendar.js`), or ask to be emailed instead. Nothing is booked.
- The live demo (in-browser-demo.html) asks only for a work email, opens the demo in a new tab straight away and says the link is emailed too (`assets/instant.js`). The demo it opens is the new Lepide console prototype; `DEMO` at the top of that file sets it.
- The stray SMS-consent text copied from the live site is gone from both pages.

## Support and contact

- support.html starts with "What do you need help with?": urgent issues go to the phone lines (option 2), configuration questions to the knowledgebase and how-to guides, and licences to the Customer Portal. A table gives the first-response targets by severity for Full and Evaluation Support (2, 4 and 8 hours, 24x5) and Limited Support (8, 12 and 24 business hours), and the page lists what to have ready. These come from the Lepide customer support reference guide.
- Contact us starts with "What can we help with?". Technical support, A demo and Becoming a partner each show a faster route under the chips. Phone and company size are optional, and the done panel says how the team replies. Phone numbers use one format.

## Phones

- Articles keep an "On this page" bar in view under the menu. It names the section you are reading and opens the full list.
- Code scrolls sideways instead of breaking words, and wide tables show a shadow on the side with more to see. Both can be scrolled with the keyboard.
- On Book a demo, the live demo, pricing, Contact us, Become a partner, Register a deal, the free trial and resource downloads, the form comes straight after the heading and intro; bullets, FAQs, quotes and covers follow it.
- `tools/tidy.py` removes typed-in numbers from numbered lists and fixes a repeated figure number; the builders run it on every page.

## Positioning and trust

- The home hero keeps its AI headline. The line under it now names Active Directory, file servers and Microsoft 365, followed by a row of linked platforms (Active Directory, File servers, Microsoft 365, SharePoint, Entra ID, Exchange, All platforms).
- The products appear in one order everywhere, each with one function: Lepide Identify (data classification), Auditor (auditing and reporting), Trust (permissions analysis), Protect (access remediation), Detect (threat detection and response), Lepide AI (AI security analytics). `tools/products.py` holds the list and sets the menu and footer; the six home cards show the full name and function and open the product page.
- Company facts live in `tools/facts.py`: 98% customer satisfaction, offices in Austin, Flimwell and Noida, and Gartner Peer Insights 4.5, linked from the footer. The builders apply it to every page. The pricing page was left as it is, so its "1,200+ customers" still differs from "thousands" elsewhere.
- There is no Security and trust page and no case study metrics: the live site has no certifications, data handling details or customer numbers to draw on. Both need facts from Lepide.

## Authors, dates and topics

- Every article byline opens the author's page (`author-*.html`, 10 writers): their bio from the live "About the author" box and all their articles, searchable and filtered by type.
- Articles first published three or more years ago carry a note under the date saying so and pointing to the how-to guides and support. There are no "last reviewed" dates, because the live site has none.
- `tools/topics.py` is the one topic system: Active Directory, File servers, Microsoft 365, Permissions and access, Compliance, Threats and ransomware, and AI security. Each has a hub page (`topic-*.html`) with the product and solution pages to start from, free tools, and every post, guide, live session and resource on it. Articles link to up to two hubs from their chip row, and the blog and how-to indexes list the hubs. A page joins a topic when its title or file name matches the topic's words.
- `python3 -I tools/build_index.py .` writes the author pages and hubs along with the indexes.

## Portals

- customer-portal.html (`tools/build_portal.py`) says what the Customer Portal is for, with a "First time here?" panel on getting access, and links to its sign-in, access request and password reset pages.
- `tools/build_auth.py` builds those pages in one sign-in layout: portal-sign-in.html, portal-request-access.html (the live form's fields, licence ID included), portal-reset-password.html, and for partners partner-portal.html and partner-reset-password.html. Like every form here they send nothing; a password typed in is wiped as soon as the form is sent, and the Show button reveals it while typing.
- `tools/ctas.py` points links that still went to lepide.com at the local page wherever one exists (portals, old product addresses, demo and quote requests). What stays on lepide.com is documents: the legal and datasheet PDFs, full-size screenshots, and the documentation centre.

## Knowledgebase articles

- The whole live knowledgebase (lepide.com/knowledgebase) is local: all 204 articles (202 for the Data Security Platform, 2 for Active Directory Self Service) as `kb-<slug>.html`. They use the article layout: author, updated date and reading time, an "On this page" bar, scrolling tables and code blocks, Confluence's info boxes as notes, a "Still stuck?" route to support, and "More in this section" from the same place in the tree.
- `tools/kb-tree.json` is the live library's own navigation tree (title, page id, slug and section path for every article, in its order). `tools/build_kb.py` reads it for the article list, breadcrumbs, section chips and related articles. To rebuild: `<venv>/bin/python -I tools/build_kb.py <site root> <folder of saved articles>`, then `python3 -I tools/ctas.py .` and `python3 -I tools/build_index.py .`.
- knowledgebase-library.html is the full library: every section as an expandable tree with article counts, and a title filter that opens matching sections and updates the counts. Each section has an anchor (for example `#kb-lepide-data-security-platform-user-guides`), which the article section chips and the Knowledgebase page's "All N articles" links open.
- The step screenshots stay as they are and load from Lepide's Confluence. Long paths and file names wrap on phones; code blocks scroll sideways and can be focused with the keyboard.
- `tools/kb-articles.json` lists the built articles. Site search covers all of them and the library page.


## Voice assistant (ElevenLabs)

A talking assistant that only knows Lepide, shown on every page through `assets/voice-agent.js`.

- Knowledge: `agent/knowledge/*.md`, built from this site's own pages (products, solutions, platforms, compliance, company, the 204 knowledgebase articles, how-to guides, customer stories and news; no blog posts, no pricing). Rebuild after content changes: `<venv>/bin/python -I tools/build_agent_kb.py .`
- Rules: `agent/system-prompt.md` (Lepide only, knowledge base only, no prices, short spoken answers) and `agent/first-message.txt`.
- After content changes: rebuild the knowledge, then `ELEVENLABS_API_KEY=... python3 -I tools/elevenlabs_sync.py .` to update the agent in place. `lepide-core-facts.md` is attached in prompt mode so the basics (products, platforms, compliance, next steps) are always in mind.
- Create the agent once, with your own key in the environment (never stored): `ELEVENLABS_API_KEY=... python3 -I tools/elevenlabs_setup.py . www.lepide.com localhost`. It uploads the knowledge, creates the agent and writes its id into `assets/voice-agent.js`. Until that id is set the loader does nothing and loads nothing.
- Pages: `python3 -I tools/add_voice_agent.py .` adds the loader to every page; re-run it after any page build.
- Actions: `agent/tools.json` defines `open_page` (book a demo, live demo, free trial, contact, support, pricing); `assets/voice-agent.js` carries it out. Widget look and labels: `agent/widget.json`; spoken name: `agent/pronunciation.json`. All applied by `tools/elevenlabs_sync.py`, which asks for the key in a hidden pop-up.
- Languages: `agent/languages.json` (en plus de, fr, es, it, nl, pt, ja, each with its own greeting). The widget picks the visitor's browser language; add `?lang=fr` to any page to test one. The base voice model must stay `eleven_flash_v2` (ElevenLabs requires it for English agents).
- The widget needs the agent to be public (authentication off, the script sets this); the allowlist limits it to the domains you pass.

### Moving the assistant to a new ElevenLabs account
Everything that defines the assistant lives in this project, not only in ElevenLabs: `agent/knowledge/` (what it knows), `agent/system-prompt.md` and `agent/booking-prompt.md` (how it behaves), `agent/widget.json` and `agent/lepide-avatar.png` (how it looks), `agent/languages.json`, `agent/pronunciation.json`, `agent/tools.json`, `agent/privacy.json` and `agent/account.json` (allowed domains). To move to a new account or key, run `python3 -I tools/elevenlabs_sync.py .` and paste the new key in the pop-up. The script sees the agent is not in that account, creates it, applies everything, and points `assets/voice-agent.js` (and the cache version on every page) at the new agent. In-conversation booking is switched off on a move, because the HubSpot token lives in the old account: run `tools/hubspot_secret.py` again to restore it. Check the new account's plan allows the same features (knowledge size, pronunciation dictionaries, removing the ElevenLabs branding).

## Hero visuals as SVG images

- The hero visual on product, coverage and solution pages is an SVG image (`assets/heroes/<page>-hero.svg`), not HTML, so search engines and AI crawlers read the page's copy rather than the mock-up's sample data. The old HTML visual's description is the image's alt text.
- `python tools/hero_svg.py . assets/heroes page.html ...` makes static ones: headless Chrome (Playwright, the installed Chrome) renders the page under reduced motion, prints just the visual to a vector PDF, and PyMuPDF turns it into SVG with all text as outlines (no web fonts inside). Soft shadows are dropped while printing and one SVG drop shadow is added back, so the files stay vector.
- `python tools/hero_svg_anim.py assets/heroes lepide-auditor.html ...` makes the animated ones for the product pages: the dashboard and its two floating cards are captured as aligned layers and merged into one SVG whose own CSS makes the cards rise in and drift (still under reduced motion).
- `python tools/hero_swap.py . <version>` swaps each page's HTML visual for its image, placed exactly where the HTML was. The swap saves each original HTML visual in `tools/hero-src/`; the capture scripts put it back in the browser before capturing. To change a visual, edit its file there and re-run the capture for that page. Serve the site on port 8765 first.


## HubSpot forms and chat

- `assets/hubspot.js` (on every page) switches the site to HubSpot forms and HubSpot chat, as the review asked. It is off until `PORTAL_ID` and the form IDs at its top are filled in; until then the site's own forms and the voice assistant keep working.
- Each entry in `FORMS` maps one of our forms (newsletter, live-session registration, gated resources, free-tool downloads, demo, contact, partner, deal registration, jobs, ROI) to a HubSpot form ID. Leave an ID empty to keep our form for that one. Portal sign-in forms and search stay ours.
- With `CHAT = true` HubSpot's tracking and chat load and the ElevenLabs assistant (`assets/voice-agent.js`) stays off.

## Launch (SEO)

See `launch/README.md`: 1,629 301 redirects from the old lepide.com URLs (Apache, nginx, Vercel and CSV), and `tools/launch_seo.py`, which removes `noindex` and adds canonicals, a sitemap and a production robots.txt when run with `--apply` on launch day. FAQs are in the HTML with FAQPage structured data (`tools/faq_static.py`).
