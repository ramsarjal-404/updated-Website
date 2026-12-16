"""Content audit fix for lepide-auditor.html: put the live page's headings and copy back into the redesigned sections.
Every word comes from the live page (www.lepide.com/lepideauditor/); only the emphasis (<strong>/<em>) is design.
usage: python -I tools/audit_fix_auditor.py <site root>"""
import sys, re, pathlib
p = pathlib.Path(sys.argv[1]) / 'lepide-auditor.html'; s = p.read_text(encoding='utf-8')
H = {  # element id or marker -> (new heading html, new paragraph text)
    'trailTitle': ('Real-time auditing for Active Directory, file servers, and <strong>cloud platforms</strong>.',
                   'Built for IT professionals. Ensure that you are able to proactively and continuously audit, monitor and alert on changes to systems, configurations and data. With Lepide Auditor, you can audit any change made on-premise or in the cloud to help you improve visibility, security and compliance-readiness.'),
    'changeTitle': ('Fast and simple change audit reports for <strong>user directories and file servers</strong>.',
                    'Audit changes and interactions on a wide variety of on-premises and cloud platforms, including Active Directory, File Server, Exchange, Microsoft 365, and more with Lepide Auditor. Audit how your users are interacting with your sensitive data, including moving, copying, renaming, modifying, deleting, and more. Consolidate raw log data into actionable, easy-to-understand reports. Access hundreds of pre-defined audit reports or customize your own reports to get the information you need.'),
    'stateTitle': ('State in time audit reports to identify <strong>risky configurations</strong>.',
                   'Lepide Auditor identifies states and configurations that are posing risk to your sensitive data. Spot data open to all users through open shares, identify inactive users and stale data, list users with non-compliant passwords, and much more.'),
    'opsTitle': ('Speed up and simplify IT management with <strong>instant visibility and control</strong>.',
                 'Lepide Auditor will help you speed up and simplify time-consuming tasks that often consume the free time of the IT team. Lepide Auditor can easily restore unwanted changes, such as deleted objects, investigate the source of account lockouts in AD, and remind users to reset their passwords at regular intervals. This frees up your IT team to focus on more important tasks, such as maintaining the security of your sensitive data and identities.'),
    'cpTitle': ('Ease your journey <strong>towards compliance</strong>.',
                'Lepide Auditor comes packaged with hundreds of pre-defined reports designed to help your organization meet the audit requirements of compliance regulations, including GPDR, HIPAA, FISMA, PCI, GLBA, SOX, CCPA, and more. Speed up incident investigations and bolster your incident response with interactive, searchable reporting of events.'),
}
for hid, (h2, para) in H.items():
    m = re.search(r'(<h2 id="%s">)(.*?)(</h2>\s*<p>)(.*?)(</p>)' % hid, s, re.S)
    assert m, hid
    s = s[:m.start()] + m.group(1) + h2 + m.group(3) + para.replace('’', '’') + m.group(5) + s[m.end():]
old_h1 = '<h1>Every change. <em>Who, what, when and where.</em></h1>'
assert old_h1 in s
s = s.replace(old_h1, '<h1>Change Auditing and <em>Reporting Solution</em></h1>', 1)
p.write_text(s, encoding='utf-8'); print('lepide-auditor.html: H1 and 5 sections restored to the live copy')
