# Builds customer-portal.html: the front door to the Lepide Customer Portal. The portal itself is a sign-in page on
# lepide.com; this page says what it is for and sends people to the real sign-in, access request and password reset.
# It never asks for a password. What the portal does comes from the customer support reference guide.
# usage: python3 -I tools/build_portal.py <site root>
import re, sys, pathlib
root = pathlib.Path(sys.argv[1])
s = (root / 'about-us.html').read_text(encoding='utf-8')
head_top = s[:s.index('<title>')]
links = s[s.index('<link rel="preconnect"'):s.index('</head>')]
links = re.sub(r'<link rel="stylesheet" href="assets/(about|library)\.css[^"]*">\n?', '', links)
body_top = re.sub(r'(<a [^>]*?) aria-current="page"', r'\1', s[s.index('</head>'):s.index('<main id="main">')])
footer = re.sub(r'(<a [^>]*?) aria-current="page"', r'\1', s[s.index('</main>') + 7:s.index('<script src="assets/site.js')])
scripts = s[s.index('<script src="assets/site.js'):]
# this page's own menu and footer links mark it as the current page
for part in ('body_top', 'footer'):
    v = globals()[part].replace('href="https://www.lepide.com/customerportal/"', 'href="customer-portal.html"')
    globals()[part] = re.sub(r'href="customer-portal\.html"(?! aria-current)', 'href="customer-portal.html" aria-current="page"', v)
scripts = re.sub(r'<script src="assets/(about|fx-glyph-sonar|fx-mark)\.js[^"]*"></script>\n?', '', scripts)

LIVE = 'portal-sign-in.html'
REQ = 'portal-request-access.html'
RESET = 'portal-reset-password.html'
I = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
OUT = I('<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>')
TICKET = I('<path d="M4 7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-2a2 2 0 0 0 0-4z"/><path d="M14 5v12" stroke-dasharray="2 2"/>')
TRACK = I('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>')
TEAM = I('<circle cx="9" cy="9" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0M16 6.5a3 3 0 0 1 0 5.6M17.5 14.5A5.5 5.5 0 0 1 20.5 19"/>')
PHONE = I('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/>')

MAIN = f'''<section class="co-hero pt-hero" id="top">
    <div class="wrap pt-wrap">
      <div class="pt-copy">
        <nav class="lib-crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="support.html">Support</a><span aria-hidden="true">/</span><span aria-current="page">Customer Portal</span></nav>
        <p class="eyebrow" style="margin-top:14px">For Lepide customers</p>
        <h1 class="co-h1">Customer <em>Portal.</em></h1>
        <p class="co-lede">Raise a support request, follow its progress and see which engineer has it, all in one place. Sign in with the account Lepide set up for your organisation.</p>
        <div class="pt-ctas"><a class="btn btn-primary" href="{LIVE}"><span>Sign in to the portal</span></a></div>
        <p class="pt-small">Forgotten your password? <a href="{RESET}">Reset it</a>.</p>
      </div>
      <aside class="pt-first" aria-labelledby="ptFirst">
        <p class="pt-k">First time here?</p>
        <h2 id="ptFirst">Getting into the portal</h2>
        <ol class="pt-how">
          <li><b>Request access</b><span>The portal is for organisations that use Lepide. Ask for an account with your work email.</span></li>
          <li><b>Wait for approval</b><span>Lepide checks your request and sets up your account.</span></li>
          <li><b>Sign in</b><span>Raise support requests and follow them through to resolution.</span></li>
        </ol>
        <a class="btn btn-primary pt-req" href="{REQ}">Request access</a>
        <p class="pt-not">Not a Lepide customer yet? <a href="free-trial.html">Start a free trial</a> or <a href="lepide-demo.html">book a demo</a>.</p>
      </aside>
    </div>
  </section>

  <section class="co-sec tight" aria-labelledby="ptDo">
    <div class="wrap">
      <h2 class="co-h2" id="ptDo">What you can do there</h2>
      <ul class="pt-dos">
        <li><i>{TICKET}</i><b>Raise a support request</b><span>The form asks for what our engineers need, so your request is ready to work on.</span></li>
        <li><i>{TRACK}</i><b>Track your tickets</b><span>See where each request is, and when and to whom it was assigned.</span></li>
        <li><i>{TEAM}</i><b>Work with the engineer</b><span>Follow up on the ticket as you and the engineer work through the issue together.</span></li>
      </ul>
    </div>
  </section>

  <section class="co-sec co-band last" aria-labelledby="ptElse">
    <div class="wrap pt-else">
      <div class="pt-urgent"><span class="co-sev">Urgent?</span><h2 class="co-h2" id="ptElse">Production down? Call instead.</h2><p>For a high-severity issue, call and choose option 2 for the next available engineer. First response within 2 hours with Full Support.</p>
        <p class="pt-calls"><a href="tel:+18008140578">{PHONE}+1 800 814 0578</a><a href="tel:+442080995403">{PHONE}+44 20 8099 5403</a></p></div>
      <div class="pt-links"><h3>Other ways to get help</h3>
        <a href="support.html#triage"><b>Support options</b><span>Which route is fastest for your issue</span></a>
        <a href="support.html#targets"><b>Response targets</b><span>By severity and support plan</span></a>
        <a href="knowledgebase.html"><b>Knowledgebase</b><span>Configuration and how-to answers</span></a>
        <a href="mailto:support@lepide.com"><b>support@lepide.com</b><span>Goes to a ticketing system watched 24x5</span></a>
      </div>
    </div>
  </section>
'''
doc = (head_top + '<title>Customer Portal · Lepide</title>\n<meta name="description" content="Sign in to the Lepide Customer Portal to raise and track support requests.">\n'
       + links + '<link rel="stylesheet" href="assets/library.css?v=4">\n<link rel="stylesheet" href="assets/company.css?v=11">\n<link rel="stylesheet" href="assets/portal.css?v=2">\n'
       + body_top + '<main id="main">\n' + MAIN + '</main>' + footer + scripts)
(root / 'customer-portal.html').write_text(doc, encoding='utf-8')
print('wrote customer-portal.html', len(doc))
