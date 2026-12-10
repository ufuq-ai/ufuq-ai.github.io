"""Self-hosted fonts for the public site (2.2.5).

The source page (tools/src/ai-horizon.html, the Claude copy) loads its fonts from Google Fonts, and the English
edition asks for one more family (IBM Plex Sans, through tools/src/en/ui.py). The public builds (build_public.py and
build_en.py) replace those three <link> lines with the same font files served from this repository (fonts/): one
small inline <style> with the @font-face rules, plus <link rel="preload"> for the two files the first screen needs.
So the page no longer waits for fonts.googleapis.com before it can draw anything, and works the same offline.

The files and rules are Google's own (fetched with a current Chrome user agent): the same woff2 files, weights and
unicode-range subsets, with font-display:swap. A browser downloads a file only when the page shows a character in
its range. The fonts are under the SIL Open Font License 1.1 (fonts/OFL-*.txt).

To change the fonts or weights: edit FAMILIES below (and the link in the source), then run
    python3 tools/fonts.py fetch
which downloads the files again into fonts/ and rewrites fonts/fonts.css. The build stops with a message if the
source asks for a family or weight that fonts/fonts.css does not have.
"""
import os
import re
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'fonts')
CSS = os.path.join(DIR, 'fonts.css')
# every family and weight the two editions ask for (the Arabic link plus IBM Plex Sans for the English edition)
FAMILIES = ('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600;700'
            '&family=IBM+Plex+Sans+Arabic:wght@400;500;600&family=Cairo:wght@600;700;800&display=swap')
SLUG = {'Cairo': 'cairo', 'IBM Plex Sans Arabic': 'plex-arabic', 'IBM Plex Sans': 'plex-sans', 'IBM Plex Mono': 'plex-mono'}
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
# the three lines the source has in its <head> (the English build changes only the link's address)
LINKS = re.compile(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\n'
                   r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\n'
                   r'<link rel="stylesheet" href="(https://fonts\.googleapis\.com/css2\?[^"]+)">\n')
RULE = re.compile(r'/\* ([\w-]+) \*/\s*@font-face \{(.*?)\}', re.S)


def stop(msg):
    print('fonts: ' + msg)
    sys.exit(1)


def wanted(url):
    """{family: {weights}} from a Google Fonts css2 address."""
    out = {}
    for fam in urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)['family']:
        name, _, axes = fam.partition(':')
        out[name] = {int(w) for w in axes.split('@')[1].split(';')} if axes else {400}
    return out


def rules():
    """The @font-face rules of fonts/fonts.css, in order: (family, weight, block)."""
    if not os.path.exists(CSS):
        stop('fonts/fonts.css is missing: run python3 tools/fonts.py fetch')
    out = []
    for block in re.findall(r'@font-face \{.*?\}', open(CSS, encoding='utf-8').read(), re.S):
        fam = re.search(r"font-family: '([^']+)'", block).group(1)
        out.append((fam, int(re.search(r'font-weight: (\d+)', block).group(1)), block))
    return out


def inline(url, prefix):
    """Minified @font-face rules for the families and weights in url, with the files under prefix."""
    want, picked = wanted(url), []
    for fam, w, block in rules():
        if w in want.get(fam, ()):
            picked.append(block)
    have = {(f, w) for f, w, _ in rules()}
    miss = [f + ' ' + str(w) for f, ws in want.items() for w in sorted(ws) if (f, w) not in have]
    if miss:
        stop('fonts/fonts.css has no ' + ', '.join(miss) + ': add them to FAMILIES in tools/fonts.py and run python3 tools/fonts.py fetch')
    css = ''.join(picked)
    for f in set(re.findall(r'url\(([\w.-]+)\)', css)):
        if not os.path.exists(os.path.join(DIR, f)):
            stop('fonts/' + f + ' is missing: run python3 tools/fonts.py fetch')
    css = re.sub(r'\s*([{};:,])\s*', r'\1', css).replace(';}', '}')
    return re.sub(r'url\(([\w.-]+)\)', lambda m: 'url(' + prefix + m.group(1) + ')', css)


def swap(head, prefix, preload):
    """Replace the Google Fonts lines in a page <head> with the self-hosted fonts."""
    found = LINKS.findall(head)
    if len(found) != 1:
        stop('the Google Fonts lines in the page <head> changed (found %d); update LINKS in tools/fonts.py' % len(found))
    for f in preload:
        if not os.path.exists(os.path.join(DIR, f)):
            stop('fonts/' + f + ' (preload) is missing')
    tags = ''.join('<link rel="preload" href="%s%s" as="font" type="font/woff2" crossorigin>' % (prefix, f) for f in preload)
    return LINKS.sub(lambda m: tags + '<style>' + inline(m.group(1), prefix) + '</style>\n', head)


def fetch():
    get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=60).read()
    css = get(FAMILIES).decode('utf-8')
    found = RULE.findall(css)
    if not found:
        stop('no @font-face rules in the Google Fonts answer')
    weights = {}
    for _, body in found:
        weights.setdefault(re.search(r'url\((\S+?)\)', body).group(1), set()).add(re.search(r'font-weight: (\d+)', body).group(1))
    os.makedirs(DIR, exist_ok=True)
    names, out = {}, []
    for subset, body in found:
        fam = re.search(r"font-family: '([^']+)'", body).group(1)
        w = re.search(r'font-weight: (\d+)', body).group(1)
        url = re.search(r'url\((\S+?)\)', body).group(1)
        if url not in names:
            # a file shared by several weights is a variable font: no weight in its name
            names[url] = SLUG[fam] + ('' if len(weights[url]) > 1 else '-' + w) + '-' + subset + '.woff2'
            data = get(url)
            if data[:4] != b'wOF2':
                stop(url + ' is not a woff2 file')
            open(os.path.join(DIR, names[url]), 'wb').write(data)
        out.append('/* %s */\n@font-face {%s}\n' % (subset, body.replace(url, names[url])))
    open(CSS, 'w', encoding='utf-8').write(
        '/* Fonts of the public site, served from this folder (tools/fonts.py). From Google Fonts:\n   ' + FAMILIES +
        '\n   SIL Open Font License 1.1: OFL-cairo.txt, OFL-ibm-plex-sans-arabic.txt, OFL-ibm-plex-sans.txt, OFL-ibm-plex-mono.txt */\n' + ''.join(out))
    print('fonts: %d rules, %d files in fonts/' % (len(out), len(names)))


if __name__ == '__main__':
    if sys.argv[1:] == ['fetch']:
        fetch()
    else:
        print(__doc__)
