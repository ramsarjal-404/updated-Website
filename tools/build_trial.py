# Builds free-trial.html: the 20-day free trial, from the About page's header and footer and the contact form's look.
# The promise and the three "what you can try" points come from the live trial page (lepide.com/download.html);
# system requirements link to the live knowledge base. The form asks for three things and sends nothing anywhere.
# usage: python3 -I tools/build_trial.py <site root>
import re, sys, pathlib
root = pathlib.Path(sys.argv[1])
s = (root / 'about-us.html').read_text(encoding='utf-8')
head_top = s[:s.index('<title>')]
links = s[s.index('<link rel="preconnect"'):s.index('</head>')]
links = re.sub(r'<link rel="stylesheet" href="assets/(about|library)\.css[^"]*">\n?', '', links)
body_top = re.sub(r'(<a [^>]*?) aria-current="page"', r'\1', s[s.index('</head>'):s.index('<main id="main">')])
footer = re.sub(r'(<a [^>]*?) aria-current="page"', r'\1', s[s.index('</main>') + 7:s.index('<script src="assets/site.js')])
scripts = s[s.index('<script src="assets/site.js'):]
scripts = re.sub(r'<script src="assets/(about|fx-glyph-sonar|fx-mark)\.js[^"]*"></script>\n?', '', scripts)
scripts = scripts.replace('<script src="https://cdn.jsdelivr.net/npm/lenis', '<script src="assets/company.js?v=6"></script>\n<script src="https://cdn.jsdelivr.net/npm/lenis', 1)
# mark the menu's trial link as this page
body_top = re.sub(r'(<a href="free-trial\.html")(?=>)', r'\1 aria-current="page"', body_top)

KB = 'https://www.lepide.com/knowledgebase/?page_id=3806855170&amp;slug=prerequisites-lepide-data-security-platform'
I = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
EYE = I('<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>')
KEY = I('<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M14.5 8.5l2 2"/>')
BELL = I('<path d="M6 9a6 6 0 0 1 12 0c0 6 2.5 7.5 2.5 7.5h-17S6 15 6 9z"/><path d="M10 20a2 2 0 0 0 4 0"/>')
TICK = I('<path d="M5 12.5l4.5 4.5L19 7.5"/>')
MAIN = f'''<section class="co-hero" id="top">
    <div class="wrap co-formhero co-formfirst">
      <div>
        <nav class="lib-crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">Free trial</span></nav>
        <h1 class="co-h1">Start your 20&#8209;day <em>free trial.</em></h1>
        <p class="co-lede">Install Lepide in your own environment and see for yourself what it finds in your Active Directory, file servers and other on-prem and cloud platforms.</p>
        <ul class="tr-gets">
          <li><i>{EYE}</i><span><b>See what&#39;s happening</b>Know what&#39;s changing in your Active Directory, file servers and other on-prem and cloud platforms.</span></li>
          <li><i>{KEY}</i><span><b>Fix unwanted access</b>Analyze permissions and remediate access people shouldn&#39;t have.</span></li>
          <li><i>{BELL}</i><span><b>Respond sooner</b>Speed up threat detection and response with real-time alerts.</span></li>
        </ul>
      </div>
      <div class="dm-card co-rv in">
        <form class="co-form" id="trForm" data-done="trDone" novalidate aria-labelledby="trT">
          <h2 id="trT">Get your download link</h2>
          <p class="co-req">Three details, and we email you the link to the installer.</p>
          <div class="dm-grid">
            <div class="dm-f full"><input id="tEmail" name="email" type="email" autocomplete="email" placeholder=" " required inputmode="email" data-business><label for="tEmail">Work email*</label><em></em></div>
            <div class="dm-f full"><input id="tName" name="name" type="text" autocomplete="name" placeholder=" " required data-name><label for="tName">Full name*</label><em></em></div>
            <div class="dm-f full"><input id="tCompany" name="company" type="text" autocomplete="organization" placeholder=" " required><label for="tCompany">Company*</label><em></em></div>
          </div>
          <button class="dm-go" type="submit"><span>Email me the download link</span><i aria-hidden="true">→</i></button>
          <ul class="tr-assure"><li>{TICK}Free for 20 days</li><li>{TICK}No credit card</li><li>{TICK}Runs in your own environment</li></ul>
          <p class="dm-legal">By submitting the form you agree to the terms in our <a href="privacy-policy.html">privacy policy</a>.</p>
        </form>
        <div class="dm-done" id="trDone" tabindex="-1" hidden>
          <span class="dm-tick" aria-hidden="true">{TICK}</span>
          <h2>Check your inbox, <span data-name-out>there</span>.</h2>
          <p>The download link for your 20-day trial is on its way. If it doesn&#39;t arrive, check your spam folder.</p>
          <ol class="dm-next"><li><b>Check the requirements</b><span>Make sure your server meets the <a href="{KB}">system requirements</a> before you install.</span></li><li><b>Install Lepide</b><span>Use the link in the email to download and run the installer.</span></li><li><b>Ask if you get stuck</b><span>Our <a href="support.html">support team</a> can help while you evaluate.</span></li></ol>
          <a class="btn btn-outline dm-alt" href="in-browser-demo.html">While you wait, try the live demo</a>
          <p class="co-note">This is a concept page. Nothing was sent. <button type="button" class="co-linkbtn" data-reset="trForm">Fill in the form again</button></p>
        </div>
      </div>
    </div>
  </section>

  <section class="co-sec co-band tr-before" aria-labelledby="trBefore">
    <div class="wrap">
      <h2 class="co-h2" id="trBefore">Before you install</h2>
      <div class="tr-two">
        <div><h3>System requirements</h3><p>Lepide runs on a server in your own environment. Check the supported operating systems, databases and permissions in the knowledge base first.</p><a class="tr-link" href="{KB}">Read the prerequisites <span aria-hidden="true">→</span></a></div>
        <div><h3>Prefer a guided look first?</h3><p>Click through the product in your browser with no install, or have an engineer show you Lepide on a call.</p><p class="tr-ctas"><a class="btn btn-primary" href="lepide-demo.html">Book a demo</a><a class="btn btn-outline" href="in-browser-demo.html">Try the live demo</a></p></div>
      </div>
    </div>
  </section>
'''
doc = (head_top + '<title>Start a 20-day free trial · Lepide</title>\n<meta name="description" content="Download a 20-day free trial of the Lepide Data Security Platform and try it in your own environment.">\n'
       + links + '<link rel="stylesheet" href="assets/demo.css?v=3">\n<link rel="stylesheet" href="assets/library.css?v=4">\n<link rel="stylesheet" href="assets/company.css?v=11">\n<link rel="stylesheet" href="assets/trial.css?v=1">\n'
       + body_top + '<main id="main">\n' + MAIN + '</main>' + footer + scripts)
(root / 'free-trial.html').write_text(doc, encoding='utf-8')
print('wrote free-trial.html', len(doc))
