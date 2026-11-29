"""Translatable text of the hand-written pages (index.html, contact.html), found and put back by source offset.

A segment is the inner markup of an element that holds text and only inline tags (a, strong, em, span, br, ...), and is not
inside another segment: a heading, a paragraph, a list item, a nav link, a button. Attribute text (alt, aria-label, title,
placeholder, meta descriptions) outside a segment is a segment too. The key of a segment is a hash of its English text
(i18n.key_of), so an English edit makes the old translation missing instead of silently stale.
"""
import html.parser, json, re
import i18n

INLINE = {"a", "abbr", "b", "br", "code", "em", "i", "img", "small", "span", "strong", "sub", "sup", "time", "kbd", "mark", "u", "s"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIP = {"script", "style", "svg", "noscript"}
ATTRS = {"alt", "aria-label", "title", "placeholder"}
META_TEXT = {"description", "keywords", "twitter:title", "twitter:description", "og:title", "og:description"}
KEEP = {"Gym Twins"}  # text that is the same in every language
# Elements that only group other elements: without text of their own they are never one segment, their children are
CONTAINERS = {"html", "head", "body", "div", "nav", "section", "header", "footer", "main", "article", "aside", "ul", "ol", "dl",
              "form", "fieldset", "details", "figure", "table", "thead", "tbody", "tr"}


class Node:
    def __init__(self, tag, attrs, start, inner, parent):
        self.tag, self.attrs, self.start, self.inner, self.parent = tag, attrs, start, inner, parent
        self.end = None
        self.children = []
        self.text = False


class Tree(html.parser.HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src
        self.lines = [0]
        for m in re.finditer("\n", src):
            self.lines.append(m.end())
        self.root = Node("#root", {}, 0, 0, None)
        self.cur = self.root
        self.feed(src)
        self.close()

    def off(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        start = self.off()
        raw = self.get_starttag_text()
        node = Node(tag, self._attr_offsets(raw, start), start, start + len(raw), self.cur)
        self.cur.children.append(node)
        if tag not in VOID and not raw.endswith("/>"):
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        start = self.off()
        raw = self.get_starttag_text()
        self.cur.children.append(Node(tag, self._attr_offsets(raw, start), start, start + len(raw), self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is self.root:
            return
        n.end = self.off()
        self.cur = n.parent

    def handle_data(self, data):
        if data.strip():
            self.cur.text = True

    @staticmethod
    def _attr_offsets(raw, start):
        out = {}
        for m in re.finditer(r'([\w:-]+)\s*=\s*"([^"]*)"', raw):
            out[m.group(1).lower()] = (m.group(2), start + m.start(2), start + m.end(2))
        return out


def _inline_only(node):
    return all(c.tag in INLINE and _inline_only(c) for c in node.children)


def _has_text(node):
    return node.text or any(_has_text(c) for c in node.children)


def _letters(s):
    plain = re.sub(r"<[^>]+>", "", s)
    plain = re.sub(r"&\w+;|&#\d+;", "", plain)
    return any(ch.isalpha() for ch in plain) and plain.strip() not in KEEP


def segments(src):
    """[(start, end, english)] in document order: text blocks, attribute values and JSON-LD descriptions."""
    tree = Tree(src)
    out = []

    def attrs_of(node):
        a = node.attrs
        for name in ATTRS:
            if name in a and _letters(a[name][0]):
                out.append((a[name][1], a[name][2], a[name][0]))
        if node.tag == "meta":
            kind = (a.get("name") or a.get("property") or ("", 0, 0))[0]
            if kind in META_TEXT and "content" in a and _letters(a["content"][0]):
                out.append((a["content"][1], a["content"][2], a["content"][0]))

    def visit(node):
        if node.attrs.get("translate", ("",))[0] == "no":
            return
        if node.tag in SKIP:
            if node.tag == "script" and node.attrs.get("type", ("",))[0] == "application/ld+json" and node.end:
                body = src[node.inner:node.end]
                if "FAQPage" not in body:
                    for m in re.finditer(r'"description":"((?:[^"\\]|\\.)*)"', body):
                        out.append((node.inner + m.start(1), node.inner + m.end(1), m.group(1)))
            return
        grouping = node.tag in CONTAINERS and not node.text
        if node.tag != "#root" and not grouping and node.end is not None and _has_text(node) and _inline_only(node):
            inner = src[node.inner:node.end]
            if _letters(inner):
                out.append((node.inner, node.end, inner))
            return
        attrs_of(node)
        for c in node.children:
            visit(c)

    visit(tree.root)
    return sorted(out)


def bundle(src):
    """{key: english} of a page, for i18n/en/html.json."""
    return {i18n.key_of(text): re.sub(r"\s+", " ", text.strip()) for _, _, text in segments(src)}


def translate(src, lang):
    """The page with every segment replaced by its translation (keys html.<hash>)."""
    t = i18n.T(lang)
    out = src
    for start, end, text in reversed(segments(src)):
        tr = t("html." + i18n.key_of(text))
        lead = text[: len(text) - len(text.lstrip())]
        trail = text[len(text.rstrip()):]
        out = out[:start] + lead + tr + trail + out[end:]
    return out
