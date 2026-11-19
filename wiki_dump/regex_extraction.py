# 2. Regex extraction
import re
import html   

TITLE_RE    = re.compile(r"<title>(.*?)</title>")
NS_RE       = re.compile(r"<ns>(\d+)</ns>")
REDIRECT_RE = re.compile(r"<redirect\s")
TEXT_RE     = re.compile(r"<text[^>]*>(.*?)</text>", re.S)
INFOBOX_RE  = re.compile(r"\{\{\s*Infobox film", re.I)
FIELD_RE    = re.compile(
    r"^\s*\|\s*([\w ]+?)\s*=\s*(.*?)(?=^\s*\|\s*[\w ]+?\s*=|\Z)", re.S | re.M)
PLOT_RE     = re.compile(
    r"^==\s*(?:Plot|Synopsis|Plot summary)\s*==\s*\n(.*?)(?=^==[^=]|\Z)", re.S | re.M | re.I)
CATEGORY_RE = re.compile(r"\[\[Category:([^\]|]+)")
YEAR_RE     = re.compile(r"\b(1[89]\d\d|20\d\d)\b")
TITLE_YEAR_RE = re.compile(r"\((\d{4}) film\)")


def tokenize(text):
    """Lowercase text and extract words, including Unicode characters."""
    return re.findall(r"[^\W_]+", text.lower(), flags=re.UNICODE)


def extract_infobox(text):
    m = INFOBOX_RE.search(text)
    if not m:
        return None
    depth, i = 0, m.start()
    while i < len(text) - 1:
        two = text[i:i + 2]
        if two == "{{":
            depth += 1; i += 2
        elif two == "}}":
            depth -= 1; i += 2
            if depth == 0:
                return text[m.start():i]
        else:
            i += 1
    return None


def clean_wiki(v):
    v = re.sub(r"<!--.*?-->", "", v, flags=re.S)
    v = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", v, flags=re.S)
    v = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", v)       # [[a|b]] -> b
    for _ in range(3):                                            # {{tpl|a|b}} -> a, b
        v = re.sub(r"\{\{[^{}|]*\|?([^{}]*)\}\}",
                   lambda m: m.group(1).replace("|", ", "), v)
    v = re.sub(r"<br\s*/?>", ", ", v, flags=re.I)
    v = re.sub(r"<[^>]+>|'{2,}|^\s*\*\s*", "", v, flags=re.M)
    return re.sub(r"\s+", " ", v).strip(" ,")


def norm_title(title):
    title = re.sub(r"\s*\([^)]*\)\s*$", "", title or "")           # drop "(2010 film)"
    return " ".join(tokenize(title))


def parse_wiki_page(xml):
    ns = NS_RE.search(xml)
    if not ns or ns.group(1) != "0" or REDIRECT_RE.search(xml):
        return None
    t = TITLE_RE.search(xml); body = TEXT_RE.search(xml)
    if not t or not body:
        return None
    text = html.unescape(body.group(1))
    infobox = extract_infobox(text)
    if infobox is None:
        return None

    fields = {k.lower().replace(" ", "_"): clean_wiki(v)
              for k, v in FIELD_RE.findall(infobox)}

    title = t.group(1)
    ty = TITLE_YEAR_RE.search(title)
    ry = YEAR_RE.search(fields.get("released", ""))
    year = int(ty.group(1)) if ty else (int(ry.group(1)) if ry else None)

    plot = PLOT_RE.search(text)
    return {
        "wiki_title": title,
        "key": norm_title(title),
        "year": year,
        "director": fields.get("director"),
        "music": fields.get("music"),
        "cinematography": fields.get("cinematography"),
        "production_company": (fields.get("production_companies")
                       or fields.get("production_company")
                       or fields.get("studio")),
        "distributor": fields.get("distributor"),
        "country": fields.get("country"),
        "based_on": fields.get("based_on"),
        "plot": clean_wiki(plot.group(1)) if plot else None,
        "categories": CATEGORY_RE.findall(text),
        "starring":  fields.get("starring"),
        "writer":    fields.get("writer"),
        "producer":  fields.get("producer"),
        "language":  fields.get("language"),
        "budget":    fields.get("budget"),
        "gross":     fields.get("gross"),
        "runtime":   fields.get("runtime"),
    }


def extract_wiki_films(pages_rdd):
    return (pages_rdd
            .filter(lambda s: "nfobox film" in s)    # cheap filter before any regex
            .map(parse_wiki_page)
            .filter(lambda r: r is not None))