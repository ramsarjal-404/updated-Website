# Transcribe live Lepide product screenshots into console-screenshot specs

You are turning the product screenshots used on www.lepide.com into JSON specs. A renderer
(`tools/console_tpl.py` is not needed by you; it is already written) redraws each spec in the new Lepide
Console design. The website reviewer's rule: **the screenshots must be accurate**, so the content must come
from the screenshot itself. Never invent columns, rows, values or numbers that the screenshot does not show.

## Your input
A list file `tools/console_specs/assign-N.txt`. Each line:
`<output file> | page: <page> | section: <section heading> | [tab: <tab label> |] screenshot: <path to .jpg/.png>`
Open every screenshot with the Read tool (it shows images) and look at it carefully. Zoom is not available,
so read small text carefully; if a value is truly unreadable, leave that cell as "" rather than guessing.

## Your output
Write ONE JSON file `tools/console_specs/part-N.json` (N = your batch number): a JSON array, one object per
line of your list, in the same order. Then reply with a short summary: how many specs, which ones were not
plain tables, and anything you could not read.

## Spec format
Common fields (all types):
- `file`: the output file name from your list (e.g. `"lepide-trust-2.svg"`).
- `source`: the screenshot file name (e.g. `"exessive-permissions.jpg"`).
- `module`: the console module that owns the screen: one of `auditor`, `identify`, `protect`, `trust`,
  `detect`, `ai`, `shield`, `grid` (grid = dashboards). Pick from the screenshot's content and the page
  (e.g. lepide-trust.html → trust; SQL/Exchange/SharePoint/AD/Entra/File Server auditing pages → auditor
  unless the screen is clearly Trust/Detect/Identify; dashboards → grid).
- `crumb`: breadcrumb array, console style: `["Home", "Lepide Auditor", "Reports", "<data source>", "<title>"]`
  (use "Lepide Trust", "Lepide Identify", "Lepide Detect", "Lepide Protect", "Lepide AI" as fits; for a
  dashboard use `["Home", "Dashboards", "<title>"]`).
- `title`: the report/screen name exactly as shown in the screenshot (fix only obvious typos). If the
  screenshot names the data source, console style appends it in brackets, e.g.
  `"All Modifications (SQL Server)"`. Do not append one that isn't evident.
- `desc`: ONE short neutral console-style line describing the report, starting "Shows …", e.g.
  "Shows all modifications made to SQL Server objects." No marketing language.
- optional `width`: canvas width in px (default 880; use 920–980 only if there are many columns).

### type "report" (default; most screenshots are tables)
- `chips`: data-source filter pills, e.g. `[["SQL Server(s)", "All"]]` (one pill naming the source; `[]` if unclear).
- `cols`: column headers exactly as shown, left to right. Include every column that is visible.
- `widths`: optional array of CSS percentages summing to ~100%, to balance long and short columns.
- `rows`: every visible row (max 8), every cell, exactly as shown. Truncated text ending in "…" or "..":
  write the full text only if it is unambiguous (e.g. "General Data Pr…" → "General Data Protection
  Regulation", "Credit Card - Ame…" → "Credit Card - American Express"); otherwise keep what is visible.
  Fix only obvious typos ("Crd" → "Card"). Keep dates, IPs, user names, paths exactly.
- Cell value types (use a plain string unless the screenshot shows one of these):
  - status/severity/result badges or coloured words → `{"pill": "Failed", "tone": "hi"}`;
    tones: `hi` red, `med` amber, `ok` green, `info` blue, `""` grey.
  - a dropdown in a cell → `{"select": "Apply Least Privilege"}`
  - a checkbox → `{"check": true}` (optionally `"label"`), a toggle → `{"toggle": true}`
  - a link-styled value → `{"link": "View"}`
- optional `total`: a record count if the screenshot shows one (otherwise rows are counted).
- optional `buttons`: override the default header buttons only if the screenshot shows different actions,
  e.g. `[["Apply", "", 1]]` (label, icon name or "", 1 = primary).

### type "board" (dashboards with charts)
`{"type": "board", "cols": 2, "widgets": [ ... ]}` — widgets in reading order, each one of:
- `{"kind": "bar", "title": "...", "labels": [...], "values": [...]}` (single series), or with
  `"series": [{"name": "...", "values": [...]}, ...]` for grouped bars; optional `"colors": [...]` per bar.
- `{"kind": "line" | "area", "title": "...", "labels": [...], "series": [{"name": "...", "values": [...]}]}`
- `{"kind": "donut", "title": "...", "items": [["label", value], ...], "center": "optional text"}`
- `{"kind": "kpis", "items": [["label", "value"], ...]}` for headline numbers
- `{"kind": "feed", "title": "...", "items": [["headline", "detail text", "time", "tone"], ...]}` for event lists
- `{"kind": "table", "title": "...", "cols": [...], "rows": [...]}` for a small table inside a dashboard
- optional `"span": 2` to make a widget full width; optional `"note"` small text right of the title.
Chart values: read them from the axis as closely as you can (they are approximate in the screenshot; that
is fine). Axis labels and legend names must be the ones shown.

### type "dialog" (wizards, settings, policy screens, forms)
`{"type": "dialog", "kick": "small label above title or \"\"", "blocks": [ ... ]}` — blocks in order:
- `{"kind": "table", "cols": [...], "rows": [...], "tools": ["Add", "Remove"]}` (tools optional)
- `{"kind": "checks", "items": [["label", true], ...]}`
- `{"kind": "fields", "items": [["Label", "value"], ["Label", "value", "unit"]]}`
- `{"kind": "note", "text": "..."}`
- `{"kind": "actions", "items": [["Back", false], ["Next", true]]}` (true = primary button)

If a screenshot fits none of these well, choose the closest type and say so in your summary.

## Example (report)
```json
{"file": "lepide-identify-1.svg", "source": "classified-files.jpg", "module": "identify",
 "crumb": ["Home", "Lepide Identify", "Reports", "File Server", "Classified Files (File Server)"],
 "title": "Classified Files (File Server)", "desc": "Shows all files classified with sensitive data patterns.",
 "chips": [["File Server(s)", "All"]],
 "cols": ["File Path", "Content Type(s)", "Compliance", "Classification Date Time"], "widths": ["20%", "27%", "31%", "22%"],
 "rows": [["912.608.010.59", "German passport number", "General Data Protection Regulation", "17-10-2023 16:10:28"],
          ["DCD01", "Credit Card - American Express", "CCPA", "21-01-2025 11:38:12"]]}
```

Rules: valid JSON (UTF-8, no comments, no trailing commas). Only write your own part file. Do not edit any
other file in the project.
