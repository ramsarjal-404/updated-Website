"""Platforms page layout (platforms.html): the same search-first hero and filterable grid as the Use Cases page, with
each platform's real logo and where it runs (cloud, on-premises, hybrid). Content lives in tools/platforms.json.
Shares markup, styles and behaviour with tools/use_cases_layout.py. Run after tools/build_company.py; safe to run again.
usage: python3 -I tools/platforms_layout.py <site root>"""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from use_cases_layout import build, apply, HERE

SHORT = {'directories': 'User directories', 'productivity': 'Productivity suites', 'storage': 'Storage platforms'}

if __name__ == '__main__':
    D = json.loads((HERE / 'platforms.json').read_text(encoding='utf-8')); A = D['areas']
    items = [it for a in A for it in a['items']]; total = len(items)
    apply(sys.argv[1], 'platforms.html', build(D, dict(
        crumb='Platforms', eyebrow=f'{total} platforms · {len(A)} groups', h1='Find your platform', noun='platform', nouns='platforms',
        placeholder='Search platforms, for example SharePoint', tries=['SharePoint', 'Microsoft 365', 'Active Directory', 'Amazon S3', 'NetApp'],
        title='All platforms', sub='Every platform Lepide audits, grouped by where your identities and data live.', filter='group', short=SHORT,
        stats=[(total, 'platforms'), (len(A), 'groups'), (1, 'platform to see them all')],
        none='Ask us about it', ask=('Don’t see yours?', 'Tell us which platform you use and we’ll let you know how Lepide covers it.', 'Ask us about it'))))
