"""Lepide no longer offers a free trial: remove the trial wording left in article copy (review, 30 Nov 2026).
Each edit is the smallest change: an invitation to try becomes an invitation to a demo (the site's own CTA), and a
sentence that only offered the trial is dropped. Kept on purpose: other vendors' trials in generic advice,
Microsoft's own trial, and the privacy policy's list of forms (legal text for Lepide's legal team).
usage: python -I tools/remove_trial_copy.py <site root>"""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
E = {
 'blog-is-lepide-auditor-an-alternative-to-manageengine-adaudit-plus.html': [('Sign up for a free trial or request a short demo with the Lepide team', 'Request a short demo with the Lepide team')],
 'blog-the-role-of-data-classification-in-data-loss-prevention-dlp.html': [(' with one of our engineers today or download free trial.', ' with one of our engineers today.')],
 'freeware-change-reporter-for-active-directory.html': [('it is recommended that you take a free trial of ', 'it is recommended that you book a demo of ')],
 'freeware-change-reporter-for-exchange-server.html': [('it is recommended that you take a free trial of ', 'it is recommended that you book a demo of ')],
 'freeware-change-reporter-for-group-policy.html': [('it is recommended that you take a free trial of ', 'it is recommended that you book a demo of ')],
 'how-to-add-remove-ad-groups-and-objects-in-groups-with-powershell.html': [(', start your free trial of ', ', book a demo of ')],
 'how-to-detect-mailbox-permission-changes-in-exchange-online.html': [('You can download the free trial to see for yourself.', 'Book a demo to see for yourself.')],
 'how-to-track-deleted-users-in-azure-active-directory.html': [(' Try it out for yourself today with our free trial.', ' Book a demo to see it for yourself.')],
 'news-lepide-launches-free-tool-to-identify-inactive-active-directory-accounts.html': [(' through a 20-day free trial.', '.')],
 'news-lepideauditor-for-active-directory-version-13-07-01-launched.html': [(' LepideAuditor for Active Directory is now also available for free trial; trial version of the software is fully functional and can be used for the period of 15 days. Addition of enhanced functionalities and facility of free trial will definitely adjoin supplementary benefits for existing as well as new users.', ' The enhanced functionalities will definitely adjoin supplementary benefits for existing as well as new users.')],
}
# paragraphs that only offered the trial download
DROP = {
 'news-active-directory-self-service-19-0-introduces-a-new-and-improved-user-interface.html': r'\s*<p><a href="[^"]*download\.html">Download free trial today</a>\.?</p>',
 'news-lepide-launches-active-directory-self-service-18-0.html': r'\s*<p><a href="[^"]*download\.html">Download free trial today</a>\.?</p>',
 # the two FAQ entries about the trial version
 'active-directory-self-service-faq.html': r'\s*<h3>I have downloaded the trial version.*?</p>\s*<h3>Is the trial version fully functional\?</h3>\s*<p>.*?</p>',
}
n = 0
for f, reps in E.items():
    p = root / f; s = p.read_text(encoding='utf-8')
    for a, b in reps:
        assert a in s, (f, a[:50]); s = s.replace(a, b)
    p.write_text(s, encoding='utf-8'); n += 1
for f, pat in DROP.items():
    p = root / f; s = p.read_text(encoding='utf-8'); s2, k = re.subn(pat, '', s, count=1, flags=re.S)
    assert k == 1, f; p.write_text(s2, encoding='utf-8'); n += 1
print('pages edited', n)
