# Terminal UI: same as before (arrows / Enter / Esc), two lists: old index and Lucene index.
# The `keyboard` library only works on Windows/with root, and PyLucene runs in Linux (Docker),
# so keys are read straight from the terminal instead.
import os
import re
import shutil
import sys

from highlight import indexed_fields

HEADERS = {
    "old": ["┏━┓╻  ╺┳┓   ╻┏┓╻╺┳┓┏━╸╻ ╻",
            "┃ ┃┃   ┃┃   ┃┃┗┫ ┃┃┣╸ ┏╋┛",
            "┗━┛┗━╸╺┻┛   ╹╹ ╹╺┻┛┗━╸╹ ╹"],
    "new": ["╻  ╻ ╻┏━╸┏━╸┏┓╻┏━╸   ╻┏┓╻╺┳┓┏━╸╻ ╻",
            "┃  ┃ ┃┃  ┣╸ ┃┗┫┣╸    ┃┃┗┫ ┃┃┣╸ ┏╋┛",
            "┗━╸┗━┛┗━╸┗━╸╹ ╹┗━╸   ╹╹ ╹╺┻┛┗━╸╹ ╹"],
}


SPECIAL = {"\r": "enter", "\n": "enter", "\x1b": "esc", "\x7f": "backspace", "\x08": "backspace",
           "\x03": "ctrl+c"}


def read_char():
    """Wait for one key press: a character, or 'up', 'down', 'left', 'right',
    'enter', 'esc', 'backspace', 'ctrl+c'."""
    if os.name == "nt":
        import msvcrt
        ch = msvcrt.getwch()
        if ch in ("\x00", "\xe0"):                       # arrow keys send two characters
            return {"H": "up", "P": "down", "K": "left", "M": "right"}.get(msvcrt.getwch(), "")
        return SPECIAL.get(ch, ch)

    import select, termios, tty
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)                                   # get keys without waiting for Enter
        data = os.read(fd, 1)
        if data == b"\x1b":                              # Esc alone, or start of an arrow key
            if select.select([fd], [], [], 0.05)[0]:
                return {b"[A": "up", b"[B": "down", b"[C": "right", b"[D": "left"}.get(os.read(fd, 2), "")
            return "esc"
        while True:                                      # letters like á, č take 2+ bytes
            try:
                ch = data.decode("utf-8")
                break
            except UnicodeDecodeError:
                if len(data) >= 4:
                    return ""
                data += os.read(fd, 1)
        return SPECIAL.get(ch, ch)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def read_key():
    """Only the keys used for browsing: 'up', 'down', 'enter', 'esc' or ''."""
    key = read_char()
    return key if key in ("up", "down", "enter", "esc") else ""


# ---------- search bar ----------
# query syntax -> colour
SYNTAX_RE = re.compile(
    r'(?P<phrase>"[^"]*"?)'                                  # "star wars"
    r'|(?P<field>\b\w+:)'                                     # director:
    r'|(?P<range>\[[^\]]*\]?|(?:>=|<=|>|<)\d*)'                # [1990 TO 1999]  >=80
    r'|(?P<op>\b(?:AND|OR|NOT)\b|(?<![^\s(])[+-])'            # AND OR NOT + -
    r'|(?P<fuzzy>[^\s:"()\[\]]*[~*?][^\s"()\[\]]*)'           # godfathr~  termin*
    r'|(?P<boost>\^[\d.]*)'                                   # ^3
    r'|(?P<paren>[()])'
)
SYNTAX_COLORS = {
    "phrase": "\033[92m",     # green
    "field": "\033[96m",      # cyan
    "range": "\033[93m",      # yellow
    "op": "\033[1;95m",       # bold magenta
    "fuzzy": "\033[91m",      # red
    "boost": "\033[94m",      # blue
    "paren": "\033[90m",      # grey
}


def colorize(query):
    """The query with its syntax coloured (plain words stay white)."""
    return SYNTAX_RE.sub(lambda m: SYNTAX_COLORS[m.lastgroup] + m.group() + "\033[0m", query)


def print_syntax_help():
    examples = ['batman', 'space AND robot', 'vampire NOT comedy', '"star wars"', 'director:nolan',
                'godfathr~', 'termin*', 'horror year:[1980 TO 1989]', 'rating:>=80', 'alien^3 ship']
    print("\033[90mQuery syntax:\033[0m " + "\033[90m · \033[0m".join(colorize(e) for e in examples))


def read_query(prompt):
    """Like input(), but the query is coloured while typing."""
    query = ""
    while True:
        sys.stdout.write("\r\033[K" + prompt + colorize(query))   # redraw the whole line
        sys.stdout.flush()
        key = read_char()
        if key == "enter":
            print()
            return query
        if key == "ctrl+c":
            print()
            raise KeyboardInterrupt
        if key == "backspace":
            query = query[:-1]
        elif len(key) == 1 and key.isprintable():
            query += key


def print_results(results, selected, offset):
    if not results:
        print("No matching movies found.")
    for rank, (movie, score) in enumerate(results, start=1):
        line = (f"{rank:02d}. \033[1m{movie.get('title', 'Unknown title')}\033[22m "
                f"({movie.get('year', 'N/A')}) - score: {score:.4f}")
        if selected == rank + offset:
            print(f"\033[94m> {line}\033[0m")
        else:
            print(line)


# ---------- movie page ----------
HL, END = "\033[1;30;103m", "\033[0m"     # highlight: black on yellow
BOLD, DIM, BLUE = "\033[1m", "\033[90m", "\033[94m"
LABEL = 13                                  # width of the label column
LIST_LIMIT = 12                             # items shown from long lists (+ all highlighted ones)
LIST_FIELDS = {"genres", "language", "director", "cast", "character", "crew", "categories"}


def paint(text, spans, start=0, end=None):
    """text[start:end] with the highlighted spans coloured."""
    end = len(text) if end is None else end
    out, pos = [], start
    for s, e in sorted(spans):
        s, e = max(s, pos), min(e, end)
        if s < e:
            out.append(text[pos:s] + HL + text[s:e] + END)
            pos = e
    return "".join(out) + text[pos:end]


def wrap(text, width):
    """Split text into lines at spaces, returns [(start, end)] of each line."""
    lines, line_start, line_end = [], None, None
    for m in re.finditer(r"\S+", text):
        if line_start is None:
            line_start, line_end = m.start(), m.end()
        elif m.end() - line_start > width:
            lines.append((line_start, line_end))
            line_start, line_end = m.start(), m.end()
        else:
            line_end = m.end()
    if line_start is not None:
        lines.append((line_start, line_end))
    return lines


def shorten_list(text, spans):
    """'a, b, a, c, ...' -> first LIST_LIMIT unique items + every highlighted item,
    returns the new text and the spans moved to it."""
    items, seen = [], set()
    for m in re.finditer(r"[^,]+", text):
        s, e = m.start() + len(m.group()) - len(m.group().lstrip()), m.end()
        key = text[s:e].strip().lower()
        if key and key not in seen:
            seen.add(key)
            items.append((s, e))

    hit = lambda s, e: any(a < e and b > s for a, b in spans)
    shown = [it for i, it in enumerate(items) if i < LIST_LIMIT or hit(*it)]

    new_text, new_spans = "", []
    for s, e in shown:
        if new_text:
            new_text += ", "
        offset = len(new_text) - s
        new_spans += [(a + offset, b + offset) for a, b in spans if a >= s and b <= e]
        new_text += text[s:e]
    if len(shown) < len(items):
        new_text += f"  (+{len(items) - len(shown)} more)"
    return new_text, new_spans


def print_field(field, value, spans):
    width = min(shutil.get_terminal_size().columns, 100)
    if not value:
        print(f"  {DIM}{field:<{LABEL}}—{END}")
        return
    if field in LIST_FIELDS:
        value, spans = shorten_list(value, spans)
    for i, (s, e) in enumerate(wrap(value, max(30, width - LABEL - 4))):
        label = f"{field:<{LABEL}}" if i == 0 else " " * LABEL
        print(f"  {DIM}{label}{END}{paint(value, spans, s, e)}")


def section(name):
    width = min(shutil.get_terminal_size().columns, 100)
    print()
    print(f"{BLUE}── {name} {'─' * max(0, width - len(name) - 4)}{END}")


def print_movie(movie, score, terms, analyzer):
    """Everything the Lucene index has about the movie, search terms highlighted.
    Labels are the index field names, so they can be used in queries (director:..., plot:...)."""
    fields = indexed_fields(movie, terms, analyzer)
    width = min(shutil.get_terminal_size().columns, 100)

    # title box
    title = fields["title"][0]
    year = fields["year"][0] or "N/A"
    right = f"score {score:.4f}"
    left_plain = f"{title} ({year})"
    gap = max(2, width - 4 - len(left_plain) - len(right))
    print(f"╭{'─' * (width - 2)}╮")
    print(f"│ {BOLD}{paint(title, fields['title'][1])}{END}{BOLD} ({year}){END}{' ' * gap}{DIM}{right}{END} │")
    print(f"╰{'─' * (width - 2)}╯")

    # numbers in one line
    def number(field, text):
        value, hit = fields[field]
        if value is None:
            return f"{DIM}{field} —{END}"
        return f"{DIM}{field}{END} " + (f"{HL}{text}{END}" if hit else text)

    v = lambda f: fields[f][0]
    facts = [number("year", f"{v('year')}"),
             number("rating", f"{v('rating')}%"),
             number("votes", f"{v('votes') or 0:,}"),
             number("duration", f"{v('duration')} min"),
             number("budget", f"${v('budget') or 0:,}"),
             number("revenue", f"${v('revenue') or 0:,}"),
             f"{DIM}wiki{END} " + (f"{HL}{v('wiki')}{END}" if fields["wiki"][1] else v("wiki"))]
    print("  " + "   ".join(facts[:4]))
    print("  " + "   ".join(facts[4:]))

    section("ABOUT")
    for field in ("genres", "language", "country", "description"):
        print_field(field, *fields[field])

    section("PEOPLE")
    for field in ("director", "cast", "character", "crew"):
        print_field(field, *fields[field])

    section("WIKIPEDIA")
    if movie.get("wiki_matched") == "1":
        print(f"  {DIM}{'page':<{LABEL}}{END}{movie.get('wiki_title')}")
        for field in ("company", "based_on", "categories", "plot"):
            print_field(field, *fields[field])
    else:
        print(f"  {DIM}no Wikipedia page joined{END}")

    print()
    print(f"{DIM}S - similar films   Esc - back{END}")


def browse(query, lists, terms, analyzer, similar):
    """lists: [(header lines, info line, results)].
    Arrows move, Enter opens a movie, Esc goes back. On a movie page S shows similar films."""
    all_results = [r for _, _, results in lists for r in results]
    total = len(all_results)
    if total == 0:
        print("No matching movies found.")
        return

    selected, mode = 1, "search results"
    while True:
        print("\n" * 50)

        if mode == "search results":
            print(f"\033[1mSearch:\033[0m {colorize(query)}")
            offset = 0
            for header, info, results in lists:
                print()
                print("\n".join(header))
                print(info)
                print()
                print_results(results, selected, offset)
                offset += len(results)

            key = read_key()
            if key == "down":
                selected = selected % total + 1
            elif key == "up":
                selected = (selected - 2) % total + 1
            elif key == "enter":
                mode = "movie entry"
            elif key == "esc":
                return

        else:
            movie, score = all_results[selected - 1]
            print_movie(movie, score, terms, analyzer)
            while True:
                key = read_char()
                if key == "esc":
                    mode = "search results"
                    break
                if key in ("s", "S"):
                    show_similar(movie, analyzer, similar)
                    break                                # back on this movie page afterwards


def show_similar(movie, analyzer, similar):
    """Films similar to the movie (same genres, director, cast, wiki categories), as a new list."""
    query, results, count, terms = similar(movie)
    header = [f"\033[1;94mSIMILAR TO: {movie.get('title')} ({movie.get('year')})\033[0m"]
    info = f"Lucene BM25, {count} matches (shared genres ^3, director ^2, cast, categories)"
    browse(query, [(header, info, results)], terms, analyzer, similar)
