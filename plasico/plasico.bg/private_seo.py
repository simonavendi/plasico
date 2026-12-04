"""Keep this private preview out of search indexes."""

from __future__ import annotations

import re

ROBOTS_CONTENT = "noindex, nofollow, noarchive, nosnippet"
ROBOTS_META = f'<meta name="robots" content="{ROBOTS_CONTENT}"/>'

_DESC_RE = re.compile(r"\n?[ \t]*<meta\s+name=[\"']description[\"'][^>]*/?>", re.I)
_OG_RE = re.compile(r"\n?[ \t]*<meta\s+property=[\"']og:[^\"']+[\"'][^>]*/?>", re.I)
_TWITTER_RE = re.compile(r"\n?[ \t]*<meta\s+name=[\"']twitter:[^\"']+[\"'][^>]*/?>", re.I)
_ROBOTS_RE = re.compile(r"<meta\s+name=[\"']robots[\"'][^>]*/?>", re.I)
_JSONLD_RE = re.compile(
    r"\n?[ \t]*<script[^>]*type=[\"']application/ld\+json[\"'][^>]*>.*?</script>",
    re.I | re.S,
)
_CANONICAL_RE = re.compile(r"\n?[ \t]*<link\s+rel=[\"']canonical[\"'][^>]*/?>", re.I)
_CHARSET_RE = re.compile(r"(<meta charset=[\"']utf-8[\"']\s*/?>)", re.I)
_HEAD_RE = re.compile(r"(<head[^>]*>)", re.I)


def apply_private_seo(html: str) -> str:
    """Strip public SEO tags and force a noindex robots directive."""
    html = _DESC_RE.sub("", html)
    html = _OG_RE.sub("", html)
    html = _TWITTER_RE.sub("", html)
    html = _JSONLD_RE.sub("", html)
    html = _CANONICAL_RE.sub("", html)
    if ROBOTS_META in html and len(_ROBOTS_RE.findall(html)) == 1:
        return html
    html = _ROBOTS_RE.sub("", html)
    if _CHARSET_RE.search(html):
        html = _CHARSET_RE.sub(rf"\1\n  {ROBOTS_META}", html, count=1)
    elif _HEAD_RE.search(html):
        html = _HEAD_RE.sub(rf"\1\n  {ROBOTS_META}", html, count=1)
    else:
        html = ROBOTS_META + "\n" + html
    return html
