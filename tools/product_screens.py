"""Lepide product screenshots from the new Lepide console (https://lepide-neew-uii.vercel.app).

The live blog's old product screenshots are replaced by screenshots of the matching screen in the new console, stored in
assets/screens/<name>.webp. tools/build_detail.py swaps them in by the old image URL.

To capture them again: install puppeteer-core next to the script (`npm i puppeteer-core`), run
`node tools/capture-screens.js tools/screens-jobs.json` (it uses the installed Google Chrome and writes PNGs to screens-raw/),
then `python3 tools/product_screens.py screens-raw` to write the 1600px WebP files into assets/screens/.

Screenshots of other vendors' products (in the platform comparison post) are not Lepide's, so they stay as they are.
"""

# screen -> (alt text, width, height of the WebP)
SHOTS = {
    'admin-priv':   ('Users with Admin Privileges report in Lepide Trust, listing each user, the admin group that gives the rights and the user path.', 1600, 1200),
    'lockout':      ('Account Lockout report in Lepide Trust, showing who was locked out, when, from which computer, with a link to investigate why.', 1600, 1200),
    'success-auth': ('All Successful Authentication report in Lepide Auditor, showing who logged on, when, where and from which computer.', 1600, 1200),
    'failed':       ('Failed Logons report in Lepide Auditor, showing who failed to log on, when, where and the reason.', 1600, 1200),
    'outside':      ('Activity Outside of Business Hours report in Lepide Trust, listing changes made outside normal working hours.', 1600, 1200),
    'inactive':     ('Inactive Users report in Lepide Trust, listing each account with its path, email address and last logon time.', 1600, 1200),
    'never-expire': ('Users Whose Password Never Expires report in Lepide Trust, listing each account with its path and email address.', 1600, 1200),
    'pwd-policy':   ('Password Policy Changes report in Lepide Auditor, showing which policy setting changed, who changed it and when.', 1600, 1200),
    'obj-deleted':  ('Object Deleted report in Lepide Auditor, showing deleted Active Directory objects, who deleted them and when.', 1600, 1200),
    'all-obj':      ('All Object Changes report in Lepide Auditor, showing each Active Directory change, who made it and when.', 1600, 1200),
    'groups':       ('All Object Changes report in Lepide Auditor filtered to groups, showing group changes, who made them and when.', 1600, 1200),
    'admin-groups': ('All Object Changes report in Lepide Auditor filtered to admin groups such as Domain Admins and Schema Admins.', 1600, 1200),
    'gpo':          ('Group Policy Object Changes report in Lepide Auditor, showing which policy was modified, who changed it and when.', 1600, 1200),
    'user-mod':     ('User Modifications report in Lepide Auditor, showing changes to user accounts, who made them and when.', 1600, 1200),
    'perm-obj':     ('Permissions By Object report in Lepide Trust, with the folder tree and each object\'s type and owner.', 1600, 1200),
    'export':       ('Files and Folders Renamed report in Lepide Auditor with the Export menu open, offering CSV and PDF.', 1600, 1200),
    'ai':           ('Lepide AI in the Lepide console: an inbox of alerts with actions, and an assistant to ask about access, threats or compliance.', 1600, 1200),
    'copilot':      ('Lepide Copilot dashboard: inactive users with Copilot, the most inactive and most active departments, and sensitive data accessed by Copilot.', 1600, 1347),
}

# old live screenshot -> new screen
MAP = {
    'https://www.lepide.com/blog/wp-content/uploads/2017/07/ad-user-with-admin-privileges.jpg': 'admin-priv',
    'https://www.lepide.com/blog/wp-content/uploads/2016/11/account-lockout-report-web.jpg': 'lockout',
    'https://www.lepide.com/blog/wp-content/uploads/2014/11/Fig-1-Successful-User-Logon-Logoff.jpg': 'success-auth',
    'https://www.lepide.com/blog/wp-content/uploads/2014/11/Fig-2-Failed-Logon-report.jpg': 'failed',
    'https://www.lepide.com/blog/wp-content/uploads/2014/11/ouside-businesshours-login-failed.jpg': 'outside',
    'https://www.lepide.com/blog/wp-content/uploads/2026/07/lepide-ai-report.webp': 'ai',
    'https://www.lepide.com/blog/wp-content/uploads/2026/04/copilot-dashboard-lepide.webp': 'copilot',
    'https://www.lepide.com/blog/wp-content/uploads/2024/09/permissions-by-sharepoint-object.jpg': 'perm-obj',
    'https://www.lepide.com/blog/wp-content/uploads/2025/03/all-group-changes.jpg': 'groups',
    'https://www.lepide.com/blog/wp-content/uploads/2025/03/user-with-admin-priveleges.jpg': 'admin-priv',
    'https://www.lepide.com/blog/wp-content/uploads/2025/03/inactive-user.jpg': 'inactive',
    'https://www.lepide.com/blog/wp-content/uploads/2025/03/users-whose-password-never-expire.jpg': 'never-expire',
    'https://www.lepide.com/blog/wp-content/uploads/2025/03/failed-logons.jpg': 'failed',
    'https://www.lepide.com/blog/wp-content/uploads/2025/03/account-lockout-report.jpg': 'lockout',
    'https://www.lepide.com/blog/wp-content/uploads/2025/03/admin-group-changes.jpg': 'admin-groups',
    'https://www.lepide.com/blog/wp-content/uploads/2025/03/password-policy-change.jpg': 'pwd-policy',
    'https://www.lepide.com/blog/wp-content/uploads/2025/03/activity-outside-business-hours.jpg': 'outside',
    'https://www.lepide.com/blog/wp-content/uploads/2025/03/user-computer-status-change.jpg': 'user-mod',
    'https://www.lepide.com/blog/wp-content/uploads/2017/10/ad-modification-reports.jpg': 'all-obj',
    'https://www.lepide.com/blog/wp-content/uploads/2024/01/05.jpg': 'gpo',
    'https://www.lepide.com/blog/wp-content/uploads/2026/02/lepide-ai-blog.webp': 'ai',
    'https://www.lepide.com/blog/wp-content/uploads/2026/02/copilot-dashboard.webp': 'copilot',
    'https://www.lepide.com/blog/wp-content/uploads/2026/02/group-policy-comparison.webp': 'gpo',
    'https://www.lepide.com/blog/wp-content/uploads/2026/11/export-report.webp': 'export',
    'https://www.lepide.com/blog/wp-content/uploads/2024/07/object-deleted.jpg': 'obj-deleted',
}

def for_src(src):
    """(local path, alt, width, height) of the new screenshot for an old live one, or None."""
    name = MAP.get(src)
    if not name: return None
    alt, w, h = SHOTS[name]
    return f'assets/screens/{name}.webp', alt, w, h

if __name__ == '__main__':
    import glob, os, sys
    from PIL import Image
    raw = sys.argv[1]
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'screens')
    for f in sorted(glob.glob(os.path.join(raw, '*.png'))):
        im = Image.open(f).convert('RGB'); w, h = im.size
        im = im.resize((1600, round(h * 1600 / w)), Image.LANCZOS)
        im.save(os.path.join(out, os.path.basename(f)[:-4] + '.webp'), 'WEBP', quality=84, method=6)
