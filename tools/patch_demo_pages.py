# Lighter demo forms (run once; it checks before changing anything).
#  lepide-demo.html:     says what the demo is next to the form, phone is optional, and the done panel lets you
#                        pick a time straight away (assets/demo-calendar.js) instead of waiting for an email.
#  in-browser-demo.html: a work email is all it asks; the live demo opens straight away and the link is emailed as a
#                        backup (assets/instant.js). The two-step, nine-field form is gone.
# Both pages lose the stray SMS-consent text copied from the live site.
# usage: python3 -I tools/patch_demo_pages.py <site root>
import re, sys, pathlib
root = pathlib.Path(sys.argv[1])
I = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
TICK = I('<path d="M5 12.5l4.5 4.5L19 7.5"/>')
SMS = re.compile(r'\s*<section class="dm-note" aria-label="Privacy">.*?</section>', re.S)

# ------------------------------------------------------------------ Book a demo
p = root / 'lepide-demo.html'; s = p.read_text(encoding='utf-8')
if 'id="dmCal"' not in s:
    s = s.replace('<h2 id="dmTitle">Book your live demo</h2>',
                  '<h2 id="dmTitle">Book your live demo</h2>\n            <ul class="dm-expect"><li>' + TICK + 'Live and online, with a Lepide specialist</li><li>' + TICK + 'Shaped around your environment</li><li>' + TICK + 'Pick a time right after this form</li></ul>', 1)
    s = s.replace('placeholder=" " required><label for="fPhone">Phone*</label>', 'placeholder=" "><label for="fPhone">Phone (optional)</label>', 1)
    s = s.replace('<button class="dm-go" type="submit" id="dmGo"><span>Request demo</span>', '<button class="dm-go" type="submit" id="dmGo"><span>Next: pick a time</span>', 1)
    a = s.index('<div class="dm-done" id="dmDone"'); b = s.index('</div>', s.index('dm-alt', a)) + len('</div>')
    done = f'''<div class="dm-done" id="dmDone" tabindex="-1" hidden>
          <div class="cal" id="dmCal">
            <h2>Thanks, <span id="dmName">there</span>. Now pick a time.</h2>
            <p class="cal-tz">Times are in your time zone, <b id="calTz">local time</b>.</p>
            <fieldset class="cal-days"><legend>Day</legend><div id="calDays"></div></fieldset>
            <fieldset class="cal-slots"><legend>Time</legend><div id="calSlots"></div></fieldset>
            <button class="dm-go cal-ok" type="button" id="calOk" disabled><span>Choose a time</span><i aria-hidden="true">→</i></button>
            <p class="cal-alt">None of these work? <button type="button" class="co-linkbtn" id="calLater">Email me to find a time</button></p>
          </div>
          <div class="cal-booked" id="calBooked" tabindex="-1" hidden>
            <span class="dm-tick" aria-hidden="true">{TICK}</span>
            <h2>You&#39;re booked.</h2>
            <p><b id="calWhen"></b> with a Lepide specialist. A calendar invite is on its way to <b id="calMail"></b>.</p>
            <ol class="dm-next"><li><b>Accept the invite</b><span>It has the time and the link to join.</span></li><li><b>We tailor it</b><span>We shape the demo around your environment and goals.</span></li><li><b>You see Lepide live</b><span>Ask anything, on your data and identity risks.</span></li></ol>
            <a class="btn btn-outline dm-alt" href="in-browser-demo.html">While you wait, try the live demo</a>
            <p class="co-note">This is a concept page. Nothing was booked or sent. <button type="button" class="co-linkbtn" id="calChange">Change the time</button></p>
          </div>
          <div class="cal-booked" id="calEmail" tabindex="-1" hidden>
            <span class="dm-tick" aria-hidden="true">{TICK}</span>
            <h2>We&#39;ll email you to find a time.</h2>
            <p>A specialist will write to <b class="calMail2"></b> with a few times that suit you.</p>
            <a class="btn btn-outline dm-alt" href="in-browser-demo.html">While you wait, try the live demo</a>
            <p class="co-note">This is a concept page. Nothing was sent. <button type="button" class="co-linkbtn" id="calBack">Pick a time instead</button></p>
          </div>
        </div>'''
    s = s[:a] + done + s[b:]
    s = SMS.sub('', s)
    if 'assets/demo-calendar.js' not in s:
        s = re.sub(r'(<script src="assets/demo\.js[^"]*"></script>\n)', r'\1<script src="assets/demo-calendar.js?v=1"></script>\n', s, count=1)
    if 'assets/demo-flow.css' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="assets/demo-flow.css?v=2">\n</head>', 1)
    p.write_text(s, encoding='utf-8'); print('lepide-demo.html updated')

# ------------------------------------------------------------------ the live demo
p = root / 'in-browser-demo.html'; s = p.read_text(encoding='utf-8')
if 'id="iaForm"' not in s:
    a = s.index('<div class="dm-card" id="dmCard">')
    end = s.index('id="dmDone"', a); end = s.index('</div>', s.index('dm-alt', end)) + len('</div>')
    end = s.index('</div>', end) + len('</div>')   # closes .dm-card
    card = f'''<div class="dm-card" id="dmCard">
        <form class="dm-form ia-form" id="iaForm" novalidate aria-labelledby="iaT">
          <div class="dm-head"><h2 id="iaT">Open the live demo</h2><p class="ia-sub">Your work email is all we need. The demo opens straight away, and we email you the link so you can come back to it.</p></div>
          <div class="dm-f full"><input id="iaEmail" name="email" type="email" autocomplete="email" inputmode="email" placeholder=" " required aria-describedby="iaEmailErr"><label for="iaEmail">Work email*</label><em id="iaEmailErr"></em></div>
          <button class="dm-go" type="submit"><span>Open the live demo</span><i aria-hidden="true">→</i></button>
          <ul class="tr-assure"><li>{TICK}Opens in your browser</li><li>{TICK}Nothing to install</li><li>{TICK}Link emailed as a backup</li></ul>
          <p class="dm-legal">By continuing you agree to the terms in our <a href="privacy-policy.html">privacy policy</a>.</p>
        </form>
        <div class="dm-done" id="iaDone" tabindex="-1" hidden>
          <span class="dm-tick" aria-hidden="true">{TICK}</span>
          <h2>Your live demo is ready.</h2>
          <p class="ia-opened" hidden>It opened in a new tab.</p>
          <p>We&#39;ve also sent the link to <b id="iaMail"></b>, so you can come back to it any time.</p>
          <a class="btn btn-primary ia-open" target="_blank" rel="noopener">Open the live demo</a>
          <ol class="dm-next"><li><b>Click around</b><span>Auditor, Trust, Detect and Lepide AI, the way your team would use them.</span></li><li><b>Open a report</b><span>Pick a report, then generate it to see the results.</span></li><li><b>Ask us anything</b><span>Book a call with a specialist when you are ready.</span></li></ol>
          <a class="btn btn-outline dm-alt" href="lepide-demo.html">Prefer a person? Book a demo</a>
          <p class="co-note">This is a concept page. Nothing was sent. <button type="button" class="co-linkbtn" id="iaAgain">Use a different email</button></p>
        </div>
      </div>'''
    s = s[:a] + card + s[end:]
    s = SMS.sub('', s)
    s = re.sub(r'<script src="assets/demo\.js[^"]*"></script>\n', '<script src="assets/instant.js?v=1"></script>\n', s, count=1)
    if 'assets/instant.js' not in s:
        s = s.replace('<script src="assets/smooth-scroll.js', '<script src="assets/instant.js?v=1"></script>\n<script src="assets/smooth-scroll.js', 1)
    for css in ('assets/demo-flow.css?v=2', 'assets/trial.css?v=1'):
        if css.split('?')[0] not in s: s = s.replace('</head>', f'<link rel="stylesheet" href="{css}">\n</head>', 1)
    p.write_text(s, encoding='utf-8'); print('in-browser-demo.html updated')
