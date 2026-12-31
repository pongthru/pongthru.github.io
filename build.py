"""Writes the pages from pages/ into the shared frame. Run: python3 build.py

In a page, {downloads} stands for the download buttons, and {shot:name|what it shows} for a picture in assets/shots/."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
SITE = 'https://pongthru.github.io'
REPO = 'https://github.com/pongthru/pongthru'
PAGES = {
    'index': ('pongthru: all your chats, one table', 'Keep several Slack, WhatsApp, Telegram, Messenger, Teams and Zalo accounts in one desktop app, and answer them from your iPhone.', '/'),
    'privacy': ('Privacy | pongthru', 'What pongthru keeps, what leaves your devices, and how to delete it.', '/privacy'),
    'terms': ('Terms | pongthru', 'The terms for using pongthru on your computer and iPhone.', '/terms'),
    'support': ('Help | pongthru', 'Get help with pongthru on your computer and iPhone.', '/support'),
    'tailscale': ('Connect your iPhone | pongthru', 'How to set up Tailscale so that pongthru on your iPhone can reach your computer.', '/tailscale'),
    '404': ('Page not found | pongthru', 'This page does not exist.', '/404'),
}
FRAME = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{about}">
<link rel="canonical" href="{site}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{about}">
<meta property="og:url" content="{site}{path}">
<meta property="og:image" content="{site}/assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/pongthru-icon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/pongthru-icon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header><div class="wrap">
<a href="/"><picture><source srcset="/assets/pongthru-logo-dark.svg" media="(prefers-color-scheme: dark)"><img src="/assets/pongthru-logo.svg" alt="pongthru home" width="151" height="34"></picture></a>
<nav aria-label="Main"><a href="/#sites">Chat sites</a><a href="/support">Help</a><a class="get" href="/#download">Download</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<span>pongthru</span>
<nav aria-label="Footer"><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="{repo}/releases">Releases</a><a href="/support">Help</a></nav>
<p>pongthru is independent. It is not made, endorsed or sponsored by any of the chat services it opens. Their names belong to their owners.</p>
</div></footer>
</body>
</html>
'''
DOWNLOADS = '''<div class="actions">
<a class="button" data-os="mac" href="{repo}/releases/latest/download/pongthru-latest.dmg">Download for Mac</a>
<a class="button" data-os="windows" href="{repo}/releases/latest/download/pongthru-latest.exe">Download for Windows</a>
<a class="button" data-os="linux" href="{repo}/releases/latest/download/pongthru-latest.AppImage">Download for Linux</a>
</div>'''
# Written by shots.py: each picture's widths, height and whether it has a dark version.
SHOTS = json.loads((ROOT / 'assets/shots/shots.json').read_text())


def shot(found):
    name, alt, *first = found[1].split('|')
    about = SHOTS[name]
    sizes = '(max-width: 760px) 60vw, 280px' if name.startswith('phone') else '(max-width: 760px) 92vw, 860px'

    def files(look, kind):
        return ', '.join(f'/assets/shots/{name}{look}-{w}.{kind} {w}w' for w in about['widths'])

    dark = f'<source type="image/webp" media="(prefers-color-scheme: dark)" srcset="{files("-dark", "webp")}" sizes="{sizes}">' if about['dark'] else ''
    big = max(about['widths'])
    load = 'fetchpriority="high"' if first else 'loading="lazy"'
    return (f'<picture>{dark}<source type="image/webp" srcset="{files("", "webp")}" sizes="{sizes}">'
            f'<img src="/assets/shots/{name}-{big}.png" width="{big}" height="{about["height"]}" alt="{alt}" {load} decoding="async"></picture>')


for name, (title, about, path) in PAGES.items():
    body = (ROOT / 'pages' / f'{name}.html').read_text().strip()
    body = body.replace('{downloads}', DOWNLOADS.replace('"actions"', '"actions" id="download"'), 1).replace('{downloads}', DOWNLOADS)
    body = re.sub(r'\{shot:([^}]+)\}', shot, body).replace('{repo}', REPO)
    (ROOT / f'{name}.html').write_text(FRAME.format(title=title, about=about, path=path, site=SITE, repo=REPO, body=body))
