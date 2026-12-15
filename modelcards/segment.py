"""Split a stored document into numbered passages.

The reading model never copies text. It is shown the document as numbered passages and answers
with numbers. Every quote on a card is then cut from the stored document by code, at the offsets
of the passages, so a quote cannot differ from its source.

A passage is a heading, a sentence, a code block, a table caption or a table row. Each one is a
(start, end) range of the stored text. `shown` is what the reading model sees for it: the same
text with HTML layout tags removed and whitespace collapsed. A table row is shown as its cells,
each under its column header.

Not shown to the reading model, because the Hub does not render them as documentation either:
the metadata block at the top of a README (code reads it through the Hub API), HTML comments, and
in a paper the reference list.
"""
import html
import re
from dataclasses import dataclass, field

# HTML tags that only carry layout. Anything else in angle brackets stays, because documents about
# language models write tokens such as <think>, <s> or <|im_start|>.
LAYOUT_TAGS = (
    "a|abbr|b|big|blockquote|body|br|caption|center|code|col|colgroup|dd|del|details|div|dl|dt|em|"
    "figcaption|figure|font|h[1-6]|head|hr|html|i|iframe|img|ins|kbd|li|mark|ol|p|picture|pre|"
    "section|small|source|span|strike|strong|sub|summary|sup|table|tbody|td|tfoot|th|thead|tr|u|ul|video"
)
TAG = re.compile(r"</?(?:%s)\b[^>]*>" % LAYOUT_TAGS, re.I)
ANCHOR = re.compile(r"<a\b[^>]*?href\s*=\s*[\"']([^\"']+)[\"'][^>]*>(.*?)</a\s*>", re.I | re.S)
COMMENT = re.compile(r"<!--.*?-->", re.S)
MD_LINK = re.compile(r"(?<!!)\[([^\]\[]+)\](?:\([^)]*\)|\[[^\]]*\])")
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
HTML_HEADING = re.compile(r"^\s*<h([1-6])\b[^>]*>(.*?)</h\1\s*>\s*$", re.I | re.S)
ITEM = re.compile(r"^\s*(?:[-*+]|\d{1,3}[.)])\s+\S")
EMPTY_ITEM = re.compile(r"^\s*(?:[-*+]|\d{1,3}[.)])\s*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
TABLE_RULE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)*\|?\s*$")
ROW = re.compile(r"<tr\b.*?</tr\s*>", re.I | re.S)
CELL = re.compile(r"<(td|th)\b([^>]*)>(.*?)</\1\s*>", re.I | re.S)
CAPTION = re.compile(r"<caption\b[^>]*>(.*?)</caption\s*>", re.I | re.S)
SENTENCE_END = re.compile(r"[.!?][\"')\]*_`]*(\s+)(?=[A-Z0-9\"'(\[*_`<#])")
ABBREVIATIONS = {
    "e.g", "i.e", "etc", "vs", "cf", "al", "fig", "figs", "eq", "eqs", "sec", "no", "nos", "dr", "mr",
    "mrs", "ms", "prof", "inc", "ltd", "co", "corp", "approx", "resp", "st", "jr", "sr", "tab", "ref",
    "refs", "vol", "pp", "ca", "u.s", "u.k", "ver", "incl", "est",
}
# "3.2 Post-training", "A. Details", "B Hyperparameters". After a single capital the next word must be in
# lower case, so that small capitals that pdftotext splits ("F ILTERING") are not taken for headings.
PAPER_HEADING = re.compile(r"^(?:\d{1,2}(?:\.\d{1,2}){0,3}\.?\s+[A-Z][^\n.]{1,78}|[A-Z]\.?(?:\d{1,2})?\s+[A-Z][a-z]{2}[^\n.]{0,75})$")
PAPER_TITLES = {
    "abstract", "introduction", "conclusion", "conclusions", "references", "bibliography", "related work",
    "limitations", "acknowledgments", "acknowledgements", "appendix", "ethics statement", "discussion",
}


@dataclass
class Segment:
    start: int
    end: int
    kind: str                       # heading | text | code | caption | row | hidden
    shown: str = ""
    headings: tuple = ()
    page: int = 0                   # papers only, 1-based
    table: int = 0                  # rows and captions only, 1-based
    caption: str = ""               # rows only: the caption of their table, if it has one
    cells: list = field(default_factory=list)    # rows only: cell texts on the table's column grid
    header: list = field(default_factory=list)   # rows only: the header cells of the table
    n: int = 0                      # number shown to the reading model, 0 if hidden


def clean(s):
    """Text as the reading model sees it: HTML layout tags removed, link targets kept, whitespace collapsed."""
    s = COMMENT.sub(" ", s)
    s = ANCHOR.sub(lambda m: "%s <%s>" % (m.group(2), m.group(1)), s)
    return re.sub(r"\s+", " ", html.unescape(TAG.sub(" ", s))).strip()


def cell_text(s):
    """A table cell as a label: its text, a link reduced to the words of the link, no emphasis marks around it."""
    s = MD_LINK.sub(r"\1", ANCHOR.sub(r"\2", COMMENT.sub(" ", s)))
    return re.sub(r"\s+", " ", html.unescape(TAG.sub(" ", s))).strip().strip("*_ ")


def sentences(text, start, end):
    """Sentence ranges inside text[start:end]. A missed or extra split is harmless: passages are only addresses."""
    out, pos = [], start
    chunk = text[start:end]
    for m in SENTENCE_END.finditer(chunk):
        word = re.search(r"([A-Za-z][A-Za-z.]*)$", chunk[:m.start()])
        w = word.group(1).lower().strip(".") if word else ""
        if w in ABBREVIATIONS or (len(w) == 1 and chunk[m.start()] == "."):
            continue
        out.append((pos, start + m.start(1)))
        pos = start + m.end(1)
    out.append((pos, end))
    return [(a, b) for a, b in out if text[a:b].strip()]


def _trim(text, a, b):
    while a < b and text[a].isspace():
        a += 1
    while b > a and text[b - 1].isspace():
        b -= 1
    return a, b


def _lines(text):
    return [(m.start(), m.end()) for m in re.finditer(r"[^\n]*\n|[^\n]+$", text)]


def row_view(cells, header):
    if header is cells:
        return "(table header) " + " | ".join(cells)
    if len(header) == len(cells):
        return " | ".join("%s: %s" % (h, c) if h else c for h, c in zip(header, cells))
    return " | ".join(cells)


def _grid_row(row_html, carry):
    """Cells of one HTML table row on the table's column grid: a cell that spans rows or columns is
    repeated in every position it covers, so that each cell stays under its own column header.
    `carry` holds the cells that reach down from earlier rows: {column: [text, rows left]}."""
    out, col, new = {}, 0, {}
    for c in CELL.finditer(row_html):
        span = lambda name: max(1, int((re.search(name + r"\s*=\s*[\"']?(\d+)", c.group(2), re.I) or [0, 1])[1]))
        cell = cell_text(c.group(3))
        while col in carry:
            out[col] = carry[col][0]
            col += 1
        for _ in range(span("colspan")):
            out[col] = cell
            if span("rowspan") > 1:
                new[col] = [cell, span("rowspan") - 1]
            col += 1
    for k in carry:
        out.setdefault(k, carry[k][0])
    carry = {k: [t, n - 1] for k, (t, n) in carry.items() if n > 1}
    carry.update(new)
    return [out[k] for k in sorted(out)], carry


def _md_cells(text, a, b):
    row = text[a:b].strip()
    row = row[1:] if row.startswith("|") else row
    row = row[:-1] if row.endswith("|") and not row.endswith("\\|") else row
    return [cell_text(c.replace("\\|", "|")) for c in re.split(r"(?<!\\)\|", row)]


def segment_markdown(text):
    segs, heads, tables = [], [], 0
    lines = _lines(text)
    line = lambda j: text[lines[j][0]:lines[j][1]]

    def add(a, b, kind, **kw):
        a, b = _trim(text, a, b)
        if a < b:
            segs.append(Segment(a, b, kind, headings=tuple(t for _, t in heads), **kw))

    def table_at(j):
        """End of the HTML table that opens in line j, or 0 if no closed table opens there."""
        if "<table" not in line(j).lower():
            return 0
        close = re.search(r"</table\s*>", text[lines[j][0]:], re.I)
        return lines[j][0] + close.end() if close else 0

    def is_block_start(j):
        s = line(j)
        return (not s.strip() or HEADING.match(s) or FENCE.match(s) or ITEM.match(s) or EMPTY_ITEM.match(s) or table_at(j)
                or s.lstrip().startswith("<!--") or ("|" in s and j + 1 < len(lines) and TABLE_RULE.match(line(j + 1))))

    i = 0
    if lines and line(0).strip().lstrip("﻿") == "---":               # metadata block of a README
        for j in range(1, len(lines)):
            if line(j).strip() in ("---", "..."):
                add(0, lines[j][1], "hidden")
                i = j + 1
                break
    while i < len(lines):
        a, b = lines[i]
        s = text[a:b]
        if not s.strip() or EMPTY_ITEM.match(s):
            i += 1
        elif s.lstrip().startswith("<!--"):                                # HTML comment, possibly over lines
            end = text.find("-->", a)
            end = len(text) if end < 0 else end + 3
            add(a, end, "hidden")
            while i < len(lines) and lines[i][0] < end:
                i += 1
            if i and lines[i - 1][1] > end and text[end:lines[i - 1][1]].strip():
                add(end, lines[i - 1][1], "text")                          # text after the comment on its last line
        elif FENCE.match(s):
            mark = FENCE.match(s).group(1)
            j = i + 1
            while j < len(lines) and not line(j).strip().startswith(mark):
                j += 1
            add(a, lines[min(j, len(lines) - 1)][1], "code")
            i = j + 1
        elif table_at(i):
            t0, t1 = a + s.lower().index("<table"), table_at(i)
            if text[a:t0].strip():
                add(a, t0, "text")
            tables += 1
            cap = CAPTION.search(text, t0, t1)
            caption = cell_text(cap.group(1)) if cap else ""
            if cap:
                add(cap.start(), cap.end(), "caption", table=tables)
            header, carry = None, {}
            for r in ROW.finditer(text, t0, t1):
                cells, carry = _grid_row(r.group(0), carry)
                if not any(cells):
                    continue
                header = cells if header is None else header
                segs.append(Segment(r.start(), r.end(), "row", headings=tuple(t for _, t in heads), table=tables,
                                    caption=caption, cells=cells, header=header, shown=row_view(cells, header)))
            while i < len(lines) and lines[i][0] < t1:
                i += 1
            if i and lines[i - 1][1] > t1 and text[t1:lines[i - 1][1]].strip():
                add(t1, lines[i - 1][1], "text")
        elif "|" in s and i + 1 < len(lines) and TABLE_RULE.match(line(i + 1)):
            tables += 1
            header = _md_cells(text, a, b)
            segs.append(Segment(*_trim(text, a, b), "row", headings=tuple(t for _, t in heads), table=tables,
                                cells=header, header=header, shown=row_view(header, header)))
            i += 2
            while i < len(lines) and "|" in line(i) and line(i).strip():
                ra, rb = lines[i]
                cells = _md_cells(text, ra, rb)
                segs.append(Segment(*_trim(text, ra, rb), "row", headings=tuple(t for _, t in heads), table=tables,
                                    cells=cells, header=header, shown=row_view(cells, header)))
                i += 1
        elif HEADING.match(s) or HTML_HEADING.match(s):
            m = HEADING.match(s)
            level, title = (len(m.group(1)), m.group(2)) if m else (int(HTML_HEADING.match(s).group(1)), HTML_HEADING.match(s).group(2))
            heads[:] = [(lv, t) for lv, t in heads if lv < level] + [(level, cell_text(title))]
            add(a, b, "heading")
            i += 1
        else:                                                              # a paragraph or a list item
            j = i + 1
            while j < len(lines) and not is_block_start(j):
                j += 1
            for sa, sb in sentences(text, a, lines[j - 1][1]):
                add(sa, sb, "text")
            i = j
    return _number(text, segs)


def segment_pdftext(text):
    """Text from pdftotext: pages are separated by form feeds, paragraphs by blank lines."""
    segs, heads, pos, in_references = [], [], 0, False
    for page_no, page in enumerate(text.split("\f"), 1):
        for m in re.finditer(r"\S(?:.*\S)?(?:\n[ \t]*\S(?:.*\S)?)*", page):
            a, b = pos + m.start(), pos + m.end()
            first = text[a:b].split("\n", 1)[0].strip()             # a heading is often the first line of a block
            if len(first) <= 80 and (PAPER_HEADING.match(first) or first.lower() in PAPER_TITLES):
                level = first.split()[0].count(".") + 1 if first[0].isdigit() else 1
                heads[:] = [(lv, t) for lv, t in heads if lv < level] + [(level, first)]
                in_references = first.lower().lstrip("0123456789. ") in ("references", "bibliography")
                segs.append(Segment(a, a + len(first), "heading", headings=tuple(t for _, t in heads), page=page_no))
                a = a + len(first)
                if not text[a:b].strip():
                    continue
            if in_references:
                segs.append(Segment(a, b, "hidden", page=page_no))
            else:
                for sa, sb in sentences(text, a, b):
                    sa, sb = _trim(text, sa, sb)
                    segs.append(Segment(sa, sb, "text", headings=tuple(t for _, t in heads), page=page_no))
        pos += len(page) + 1
    return _number(text, segs)


def _number(text, segs):
    n = 0
    for s in segs:
        if s.kind == "hidden":
            continue
        if s.kind == "code":
            s.shown = text[s.start:s.end]
        elif s.kind != "row":
            s.shown = clean(text[s.start:s.end])
        if not s.shown or not re.search(r"\w", s.shown):
            s.kind = "hidden"                       # an image, a rule, an empty tag
            continue
        n += 1
        s.n = n
    return segs


def segment(text, form):
    """form is 'markdown' (a README) or 'pdftext' (a paper converted by pdftotext)."""
    return segment_markdown(text) if form == "markdown" else segment_pdftext(text)


def render(segs):
    """The numbered document as the reading model sees it."""
    return "\n".join("[%d] %s" % (s.n, s.shown) for s in segs if s.n)


def visible(segs):
    return {s.n: s for s in segs if s.n}
