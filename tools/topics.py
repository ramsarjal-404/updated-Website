# One topic system for all content. Each topic has a hub page (topic-<slug>.html, written by tools/build_index.py)
# that gathers products, guides, posts, free tools, live sessions and resources on it; articles link to the hub of their
# first topic (tools/build_detail.py). A page belongs to a topic when its title (or file name) matches the topic's words.
import re

TOPICS = [  # slug, name, one-line description, words that place a page in the topic
    ('active-directory', 'Active Directory', 'Audit, secure and clean up Active Directory: changes, lockouts, privileged groups and Group Policy.',
     r'active directory|\bad\b|group policy|\bgpo|domain controller|kerberos|ntlm|ldap|lockout|\bous?\b|organizational unit'),
    ('file-servers', 'File servers', 'See who can reach your file shares, who opened what, and fix risky NTFS permissions.',
     r'file server|file share|ntfs|\bfiles?\b|folders?\b|netapp|nasuni|nutanix|powerscale|isilon|open shares'),
    ('microsoft-365', 'Microsoft 365', 'Audit and secure SharePoint, OneDrive, Exchange, Teams and Entra ID.',
     r'microsoft 365|office 365|\bm365|\bo365|sharepoint|onedrive|exchange|teams\b|entra|azure ad|copilot'),
    ('permissions', 'Permissions and access', 'Least privilege, access reviews, privileged users and the permissions behind every breach.',
     r'permission|access governance|access review|least privilege|privileged|entitlement|zero trust|\biam\b|\bpam\b|access rights'),
    ('compliance', 'Compliance', 'Evidence for GDPR, HIPAA, SOX, PCI DSS, CJIS, NIST and more, without the spreadsheet work.',
     r'complian|gdpr|hipaa|\bsox\b|\bpci\b|cjis|\bnist\b|iso 27001|ccpa|glba|fisma|cmmc|\bdora\b|nis ?2|\bsoc 2\b|audit-ready|regulat'),
    ('threats', 'Threats and ransomware', 'Spot ransomware, insider threats, phishing and compromised accounts, and respond fast.',
     r'ransomware|malware|insider threat|phishing|threat|attack|breach|compromised|brute force|anomal|incident'),
    ('ai-security', 'AI security', 'Get data and access ready for Copilot and other AI tools, and control shadow AI.',
     r'\bai\b|copilot|shadow ai|generative|llm|chatgpt'),
]
_RX = [(slug, re.compile(rx, re.I)) for slug, _, _, rx in TOPICS]
NAME = {slug: name for slug, name, _, _ in TOPICS}

def topics_for(title, fname=''):
    text = f'{title} {fname.replace(".html", "").replace("-", " ")}'
    return [slug for slug, rx in _RX if rx.search(text)]

def hub(slug):
    return f'topic-{slug}.html'
