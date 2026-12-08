# Turns a Substack post's body_html into the HTML the Posts collection's Body field takes.
#
#   python3 tools/substack-to-post.py <body.html> <out.html> [overrides.json]
#
# body.html is the "body_html" value from the JSON in the Substack page's <script id="preloads-json">.
# What it does:
#   p, strong, em, ul/li and links are kept; every other attribute is dropped
#   h2 stays h2; Substack's h4 sub-heads become h3 (the post template styles h2 and h3)
#   pull quotes and call-out boxes become <blockquote>, without the bold they carry on Substack
#   footnote markers become <sup>n</sup>; the notes follow the text as <p><sup>n</sup> ...</p>, as in the other posts
#   images and the subscribe box are replaced by what overrides.json gives for them (dropped when it gives nothing);
#     a paragraph that is only small print (<sup>) straight after an image is that image's caption: {caption}
#   Google redirect links are unwrapped, utm_ parameters dropped, links holding only punctuation unlinked
# overrides.json: {"images": {"1": "<figure>...{caption}...</figure>", ...}, "subscribe": "",
#                  "replace": [["exact old", "new"], ...]}   each "old" must occur exactly once in the result
import sys, re, json
from html.parser import HTMLParser
from html import escape
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

src = open(sys.argv[1], encoding='utf-8').read()
ov = json.load(open(sys.argv[3], encoding='utf-8')) if len(sys.argv) > 3 else {}
VOID = {'img', 'br', 'hr', 'source', 'input', 'line', 'polyline', 'path'}


class N:
    def __init__(s, tag, attrs, parent):
        s.tag = tag; s.a = dict(attrs); s.k = []; s.p = parent

    def cls(s):
        return (s.a.get('class') or '').split()


class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.root = N('root', [], None); s.cur = s.root

    def handle_starttag(s, tag, attrs):
        n = N(tag, attrs, s.cur); s.cur.k.append(n)
        if tag not in VOID: s.cur = n

    def handle_startendtag(s, tag, attrs):
        s.cur.k.append(N(tag, attrs, s.cur))

    def handle_endtag(s, tag):
        c = s.cur
        while c is not s.root and c.tag != tag: c = c.p
        if c is not s.root: s.cur = c.p

    def handle_data(s, d):
        s.cur.k.append(d)


def txt(n):
    return n if isinstance(n, str) else ''.join(txt(k) for k in n.k)


def find(n, f):
    out = []
    for k in n.k:
        if isinstance(k, N):
            if f(k): out.append(k)
            out += find(k, f)
    return out


def clean_href(h):
    u = urlsplit(h)
    if u.netloc.endswith('google.com') and u.path == '/url':
        q = dict(parse_qsl(u.query))
        if q.get('q'): return clean_href(q['q'])
    q = [(k, v) for k, v in parse_qsl(u.query, keep_blank_values=True) if not k.startswith('utm_')]
    if len(q) != len(parse_qsl(u.query, keep_blank_values=True)):
        return urlunsplit((u.scheme, u.netloc, u.path, urlencode(q), u.fragment))
    return h


def inline(n, bold=True):
    if isinstance(n, str): return escape(n, quote=False)
    inner = ''.join(inline(k, bold) for k in n.k)
    if n.tag == 'a':
        if 'footnote-anchor' in n.cls(): return '<sup>%s</sup>' % txt(n).strip()
        href = n.a.get('href', '')
        if not href or not re.search(r'\w', txt(n)): return inner
        return '<a href="%s">%s</a>' % (escape(clean_href(href)), inner)
    if n.tag == 'strong' and not bold: return inner
    if n.tag in ('strong', 'em', 'sup'): return '<%s>%s</%s>' % (n.tag, inner, n.tag) if inner.strip() else inner
    if n.tag == 'br': return '<br>'
    if n.tag == 'span': return inner
    raise SystemExit('inline tag not handled: ' + n.tag)


def tidy(h):
    for _ in range(3):
        h = re.sub(r'</(strong|em)>(\s*)<\1>', r'\2', h)            # runs the editor split in two
        h = re.sub(r'<a href="([^"]*)">(\s+)', r'\2<a href="\1">', h)   # spaces at the edge of a link or of bold go outside it
        h = re.sub(r'(\s+)</a>', r'</a>\1', h)
        h = re.sub(r'(\s+)</(strong|em)>', r'</\2>\1', h)
        h = re.sub(r'<(strong|em)>(\s+)', r'\2<\1>', h)
        h = re.sub(r'(<a href="[^"]*">)<em>([^<]*)</em></a>', r'<em>\1\2</a></em>', h)
    h = re.sub(r'[  ]{2,}', ' ', h)
    h = re.sub(r'\s+([,.;:])(?=\s|<|$)', r'\1', h)
    return h.strip()


def para(n, bold=True):
    return tidy(''.join(inline(k, bold) for k in n.k))


p = P(); p.feed(src)
blocks = []; notes = []; images = 0
for n in p.root.k:
    if isinstance(n, str):
        if n.strip(): raise SystemExit('stray text: ' + n[:40])
        continue
    c = n.cls()
    if n.tag == 'p':
        h = para(n)
        m = re.fullmatch(r'<sup>([^<]+)</sup>', h)
        if m and blocks and blocks[-1][0] == 'image' and blocks[-1][2] is None:
            blocks[-1][2] = m.group(1)
        elif h:
            blocks.append(['html', '<p>%s</p>' % h])
    elif n.tag == 'h2':
        blocks.append(['html', '<h2>%s</h2>' % tidy(escape(txt(n), quote=False))])
    elif n.tag in ('h3', 'h4'):
        blocks.append(['html', '<h3>%s</h3>' % tidy(escape(txt(n), quote=False))])
    elif n.tag in ('ul', 'ol'):
        items = []
        for li in n.k:
            if not isinstance(li, N): continue
            kids = [k for k in li.k if not (isinstance(k, str) and not k.strip())]
            items.append('<li>%s</li>' % (para(kids[0]) if len(kids) == 1 and isinstance(kids[0], N) and kids[0].tag == 'p' else para(li)))
        blocks.append(['html', '<%s>%s</%s>' % (n.tag, ''.join(items), n.tag)])
    elif 'pullquote' in c or 'callout-block' in c:
        ps = [k for k in n.k if isinstance(k, N) and k.tag == 'p']
        blocks.append(['html', '<blockquote>%s</blockquote>' % '<br>'.join(para(q, bold=False) for q in ps)])
    elif 'captioned-image-container' in c:
        images += 1
        cap = find(n, lambda k: k.tag == 'figcaption')
        blocks.append(['image', images, txt(cap[0]).strip() if cap else None])
    elif 'footnote' in c:
        num = txt(find(n, lambda k: 'footnote-number' in k.cls())[0]).strip()
        for i, q in enumerate(find(find(n, lambda k: 'footnote-content' in k.cls())[0], lambda k: k.tag == 'p')):
            notes.append('<p>%s%s</p>' % ('<sup>%s</sup> ' % num if i == 0 else '', para(q)))
    elif any(x.startswith('subscription-widget') for x in c):
        blocks.append(['html', ov.get('subscribe', '')])
    else:
        raise SystemExit('block not handled: %s %s' % (n.tag, c))

out = []
for b in blocks:
    if b[0] == 'html':
        out.append(b[1])
    else:
        t = ov.get('images', {}).get(str(b[1]), '')
        cap = '<figcaption>%s</figcaption>' % escape(b[2], quote=False) if b[2] else ''
        out.append(t.replace('{caption}', cap))
        if b[2] and '{caption}' not in t: print('image %d: caption dropped: %s' % (b[1], b[2]))
html = ''.join(x for x in out if x) + ''.join(notes)
for old, new in ov.get('replace', []):
    if html.count(old) != 1: raise SystemExit('replace: %d matches for %r' % (html.count(old), old[:80]))
    html = html.replace(old, new)
open(sys.argv[2], 'w', encoding='utf-8').write(html)
print('%d characters, %d blocks, %d notes, %d images' % (len(html), len(out), len(notes), images))
