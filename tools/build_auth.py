# Builds the portal pages in one sign-in layout: a Lepide-blue panel beside a form card.
#   portal-sign-in.html, portal-request-access.html, portal-reset-password.html  (Customer Portal)
#   partner-portal.html, partner-reset-password.html                              (Partner Portal)
# Fields follow the live portal pages on lepide.com. Like every form on this site they send nothing: each form ends
# on a panel that says so. A password typed here never leaves the page.
# usage: python3 -I tools/build_auth.py <site root>
import re, sys, pathlib, html
root = pathlib.Path(sys.argv[1])
e = lambda s: html.escape(s, quote=True)
s = (root / 'about-us.html').read_text(encoding='utf-8')
head_top = s[:s.index('<title>')]
links = s[s.index('<link rel="preconnect"'):s.index('</head>')]
links = re.sub(r'<link rel="stylesheet" href="assets/(about|library)\.css[^"]*">\n?', '', links)
body_top0 = re.sub(r'(<a [^>]*?) aria-current="page"', r'\1', s[s.index('</head>'):s.index('<main id="main">')])
footer0 = re.sub(r'(<a [^>]*?) aria-current="page"', r'\1', s[s.index('</main>') + 7:s.index('<script src="assets/site.js')])
scripts = s[s.index('<script src="assets/site.js'):]
scripts = re.sub(r'<script src="assets/(about|fx-glyph-sonar|fx-mark)\.js[^"]*"></script>\n?', '', scripts)
scripts = scripts.replace('<script src="https://cdn.jsdelivr.net/npm/lenis', '<script src="assets/countries.js"></script>\n<script src="assets/company.js?v=6"></script>\n<script src="assets/auth.js?v=1"></script>\n<script src="https://cdn.jsdelivr.net/npm/lenis', 1)

I = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
TICK = I('<path d="M5 12.5l4.5 4.5L19 7.5"/>')
LOCK = I('<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>')
TICKS = lambda items: '<ul class="au-list">' + ''.join(f'<li>{TICK}<span>{t}</span></li>' for t in items) + '</ul>'

def field(fid, name, label, typ='text', auto='', req=True, full=True, extra=''):
    a = f' autocomplete="{auto}"' if auto else ''
    return (f'<div class="dm-f{" full" if full else ""}"><input id="{fid}" name="{name}" type="{typ}"{a} placeholder=" "'
            f'{" required" if req else ""}{extra}><label for="{fid}">{e(label)}{"*" if req else " (optional)"}</label><em></em></div>')
def password(fid, label='Password', auto='current-password'):
    return (f'<div class="dm-f full au-pw"><input id="{fid}" name="password" type="password" autocomplete="{auto}" placeholder=" " required>'
            f'<label for="{fid}">{label}*</label><button type="button" class="au-eye" aria-controls="{fid}" aria-pressed="false">Show</button><em></em></div>')
def country(fid):
    return f'<div class="dm-f sel full"><select id="{fid}" name="country" data-countries required><option value="" disabled selected hidden></option></select><label for="{fid}">Country*</label><em></em></div>'
def done(did, form_id, title, body, again):
    return (f'<div class="dm-done au-done" id="{did}" tabindex="-1" hidden><span class="dm-tick" aria-hidden="true">{TICK}</span>'
            f'<h2>{title}</h2><p>{body}</p><p class="co-note">This is a concept page. Nothing was sent. '
            f'<button type="button" class="co-linkbtn" data-reset="{form_id}">{again}</button></p></div>')

def page(fname, title, desc, portal, side_k, side_h, side_p, side_list, card):
    body_top, footer = body_top0, footer0
    portal_page = 'customer-portal.html' if portal == 'Customer' else 'partners.html'
    MAIN = f'''<section class="au-sec">
    <div class="wrap au-wrap">
      <div class="au-side">
        <nav class="lib-crumb au-crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="{portal_page}">{portal} Portal</a><span aria-hidden="true">/</span><span aria-current="page">{e(title)}</span></nav>
        <p class="au-k">{LOCK}Lepide {portal} Portal</p>
        <h1>{side_h}</h1>
        <p class="au-p">{side_p}</p>
        {TICKS(side_list)}
      </div>
      <div class="dm-card au-card">{card}</div>
    </div>
  </section>
'''
    doc = (head_top + f'<title>{e(title)} · Lepide {portal} Portal</title>\n<meta name="description" content="{e(desc)}">\n'
           + links + '<link rel="stylesheet" href="assets/demo.css?v=3">\n<link rel="stylesheet" href="assets/library.css?v=4">\n<link rel="stylesheet" href="assets/company.css?v=11">\n<link rel="stylesheet" href="assets/auth.css?v=2">\n'
           + body_top + '<main id="main">\n' + MAIN + '</main>' + footer + scripts)
    (root / fname).write_text(doc, encoding='utf-8'); print('wrote', fname)

CUST = ['Raise a support request with everything our engineers need', 'Track every ticket and see who has it', 'Work through the issue with the engineer']
PART = ['Register deals and follow their approval', 'Find sales and marketing material', 'Work with the Lepide partner team']

# ---- Customer Portal: sign in
page('portal-sign-in.html', 'Sign in', 'Sign in to the Lepide Customer Portal to raise and track support requests.', 'Customer',
     'Customer Portal', 'Welcome back.', 'Sign in to raise a support request and follow it through to resolution.', CUST,
     f'''<form class="co-form au-form" id="auIn" data-done="auInDone" novalidate aria-labelledby="auInT">
          <h2 id="auInT">Sign in</h2>
          <div class="dm-grid">{field('aiUser', 'username', 'Email or username', auto='username')}{password('aiPw')}</div>
          <p class="au-row"><label class="au-check"><input type="checkbox" name="remember"> Keep me signed in</label><a href="portal-reset-password.html">Forgotten password?</a></p>
          <button class="dm-go" type="submit"><span>Sign in</span><i aria-hidden="true">→</i></button>
          <p class="au-alt">New to the portal? <a href="portal-request-access.html">Request access</a></p>
        </form>
        {done('auInDone', 'auIn', 'Sign-in is not connected yet.', 'In the live portal you would now see your support tickets. This concept page does not check or keep your details.', 'Try again')}''')

# ---- Customer Portal: request access (the live form's fields)
page('portal-request-access.html', 'Request access', 'Ask for an account on the Lepide Customer Portal.', 'Customer',
     'Customer Portal', 'Get an account for your team.', 'The portal is for organisations that use Lepide. Tell us who you are and which licence you use, and Lepide sets up your account.', CUST,
     f'''<form class="co-form au-form" id="auReq" data-done="auReqDone" novalidate aria-labelledby="auReqT">
          <h2 id="auReqT">Request access</h2>
          <p class="co-req">Fields marked with an asterisk (*) are required.</p>
          <div class="dm-grid">{field('arFirst', 'firstname', 'First name', auto='given-name', full=False, extra=' data-name')}{field('arLast', 'lastname', 'Last name', auto='family-name', full=False)}
            {field('arEmail', 'email', 'Work email', 'email', 'email', extra=' inputmode="email" data-business')}
            {field('arCompany', 'company', 'Company', auto='organization', full=False)}{field('arPhone', 'phone', 'Phone', 'tel', 'tel', req=False, full=False, extra=' inputmode="tel"')}
            {field('arLicence', 'license', 'Licence ID', extra=' aria-describedby="arLicHelp"')}
            <p class="au-help full" id="arLicHelp">Your organisation's Lepide licence ID. Not sure what it is? Ask the person who manages Lepide, or <a href="support.html#triage">contact support</a>.</p>
            {country('arCountry')}</div>
          <button class="dm-go" type="submit"><span>Request access</span><i aria-hidden="true">→</i></button>
          <p class="au-alt">Already have an account? <a href="portal-sign-in.html">Sign in</a></p>
        </form>
        {done('auReqDone', 'auReq', 'Thanks, <span data-name-out>there</span>. Your request is in.', 'Lepide checks it against your licence and sets up your account. You will get your sign-in details by email.', 'Fill in the form again')}''')

# ---- Customer Portal: reset password
page('portal-reset-password.html', 'Reset your password', 'Reset your Lepide Customer Portal password.', 'Customer',
     'Customer Portal', 'Locked out?', 'Enter the email address on your portal account and we will send you a link to set a new password.', CUST,
     f'''<form class="co-form au-form" id="auRs" data-done="auRsDone" novalidate aria-labelledby="auRsT">
          <h2 id="auRsT">Reset your password</h2>
          <div class="dm-grid">{field('rsEmail', 'email', 'Account email', 'email', 'email', extra=' inputmode="email"')}</div>
          <button class="dm-go" type="submit"><span>Send reset link</span><i aria-hidden="true">→</i></button>
          <p class="au-alt"><a href="portal-sign-in.html">Back to sign in</a></p>
        </form>
        {done('auRsDone', 'auRs', 'Check your inbox.', 'If there is a portal account for that address, a link to set a new password is on its way.', 'Use a different email')}''')

# ---- Partner Portal: sign in
page('partner-portal.html', 'Sign in', 'Sign in to the Lepide Partner Portal.', 'Partner',
     'Partner Portal', 'Partner sign in.', 'For Lepide resellers, MSPs and distributors.', PART,
     f'''<form class="co-form au-form" id="ppIn" data-done="ppInDone" novalidate aria-labelledby="ppInT">
          <h2 id="ppInT">Sign in</h2>
          <div class="dm-grid">{field('ppUser', 'username', 'Email or username', auto='username')}{password('ppPw')}</div>
          <p class="au-row"><label class="au-check"><input type="checkbox" name="remember"> Keep me signed in</label><a href="partner-reset-password.html">Forgotten password?</a></p>
          <button class="dm-go" type="submit"><span>Sign in</span><i aria-hidden="true">→</i></button>
          <p class="au-alt">Not a partner yet? <a href="become-a-partner.html">Apply to become a partner</a></p>
        </form>
        {done('ppInDone', 'ppIn', 'Sign-in is not connected yet.', 'In the live portal you would now see your deals and partner material. This concept page does not check or keep your details.', 'Try again')}''')

# ---- Partner Portal: reset password
page('partner-reset-password.html', 'Reset your password', 'Reset your Lepide Partner Portal password.', 'Partner',
     'Partner Portal', 'Locked out?', 'Enter the email address on your partner account and we will send you a link to set a new password.', PART,
     f'''<form class="co-form au-form" id="ppRs" data-done="ppRsDone" novalidate aria-labelledby="ppRsT">
          <h2 id="ppRsT">Reset your password</h2>
          <div class="dm-grid">{field('prEmail', 'email', 'Account email', 'email', 'email', extra=' inputmode="email"')}</div>
          <button class="dm-go" type="submit"><span>Send reset link</span><i aria-hidden="true">→</i></button>
          <p class="au-alt"><a href="partner-portal.html">Back to sign in</a></p>
        </form>
        {done('ppRsDone', 'ppRs', 'Check your inbox.', 'If there is a partner account for that address, a link to set a new password is on its way.', 'Use a different email')}''')
