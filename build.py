"""Writes the pages from pages/ into the shared frame. Run: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent
SITE = 'https://pongthru.github.io'
REPO = 'https://github.com/pongthru/pongthru'
PAGES = {
    'index': ('pongthru: all your chats, one table', 'Keep several Slack, WhatsApp, Telegram, Messenger, Teams and Zalo accounts in one desktop app, and answer them from your iPhone.', '/'),
    'privacy': ('Privacy | pongthru', 'What pongthru keeps, what leaves your devices, and how to delete it.', '/privacy'),
    'terms': ('Terms | pongthru', 'The terms for using pongthru on your computer and iPhone.', '/terms'),
    'support': ('Help | pongthru', 'Get help with pongthru on your computer and iPhone.', '/support'),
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
<meta property="og:image" content="{site}/assets/pongthru-icon-512.png">
<link rel="icon" href="/assets/pongthru-icon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/pongthru-icon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header><div class="wrap">
<a href="/"><picture><source srcset="/assets/pongthru-logo-dark.svg" media="(prefers-color-scheme: dark)"><img src="/assets/pongthru-logo.svg" alt="pongthru home" width="151" height="34"></picture></a>
<nav aria-label="Main"><a href="/#sites">Chat sites</a><a href="/#know">Before you start</a><a href="/support">Help</a></nav>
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
for name, (title, about, path) in PAGES.items():
    body = (ROOT / 'pages' / f'{name}.html').read_text().strip().replace('{repo}', REPO)
    (ROOT / f'{name}.html').write_text(FRAME.format(title=title, about=about, path=path, site=SITE, repo=REPO, body=body))
