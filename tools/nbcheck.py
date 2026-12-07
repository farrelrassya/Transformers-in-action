"""Check cell for companion notebooks built in Colab (Notebook Builder prompt v6, section 14.3).

Usage, as the temporary last cell of the notebook:

    #@title TEMP check -- delete before delivery
    BOOK = [26, 36]                      # indices of the book's listing cells
    SETUP = [3, 4]                       # indices of the setup cells
    YARD = {"words": 5572, "share_with_number": 0.045, "you_we_per_1000": 15.1}
    SHOW = []                            # cells whose stdout should be printed
    !wget -q -O /tmp/nbcheck.py https://raw.githubusercontent.com/farrelrassya/Transformers-in-action/main/tools/nbcheck.py
    %run -i /tmp/nbcheck.py

It reads the open notebook with its outputs and prints the verification block and the reader checks.
"""
import re
import urllib.request

from google.colab import _message

nb = _message.blocking_request("get_ipynb", timeout_sec=120)["ipynb"]
cells = nb["cells"][:-1]
T = lambda v: v if isinstance(v, str) else "".join(v)
SRC = [T(c["source"]) for c in cells]
MD = lambda i: cells[i]["cell_type"] == "markdown"
NUM = re.compile(r"(?<![A-Za-z_\\])\d[\d,]*(?:\.\d+)?")
REF = re.compile(r"\b(?:[Ll]istings?|[Ff]igures?|[Ee]quations?|[Cc]hapters?|[Ss]ections?|[Tt]ables?)\s+\d+(?:\.\d+)*(?:\s*(?:and|to|-|,|or)\s*\d+(?:\.\d+)*)*")
NUMTOK = re.compile(r"(?<![A-Za-z_])\d[\d,]*(?:\.\d+)?%?|NUMMATH")
YOUWE = re.compile(r"\b(?:you|your|yours|we|our|ours|us|let['’]s)\b", re.I)
PRODUCTION = [r"\bbuild machine\b", r"\bthis build\b", r"\bReplayed\b", r"\bUnexecuted\b", r"\bprovenance\b", r"\bnamespace\b",
              r"\brungs?\b", r"\bbuckets?\b", r"\bnbformat\b", r"\bUTH\b", r"\blicen[cs]e[sd]?\b", r"\bthe builder\b", r"\bthe build\b"]
JUDGE = [r"\b[Ee]rrat(?:um|a)\b", r"\b[Cc]alibrations?\b", r"\btypos?\b", r"\bmisprint", r"\bthe (?:book|chapter|text|author) (?:is|was) (?:wrong|incorrect|mistaken)",
         r"\b(?:incorrectly|wrongly)\b"]
HYPE = [r"\bnow-legendary\b", r"\bbeautifully\b", r"\bchanged everything\b", r"\bgame-chang(?:er|ing)\b", r"\bbrutal\b", r"\bmind-blowing\b"]
UNSOURCED = [r"\bresearchers have (?:observed|found|shown|noted)\b", r"\bstudies (?:show|have shown)\b", r"\bempirically\b", r"\bit is (?:well|widely) known\b"]


def stream(c, name):
    return "".join(T(o.get("text", "")) for o in c.get("outputs", []) if o.get("output_type") == "stream" and o.get("name") == name)


def plain(s):
    s = re.sub(r"<img[^>]*>", " ", s)
    s = re.sub(r"\[!\[.*?\]\(.*?\)\]\(.*?\)", " ", s)
    return re.sub(r"https?://\S+", " ", s)


def numbers(text):
    found = []
    for m in NUM.finditer(text.replace("{,}", ",")):
        try:
            v = float(m.group(0).rstrip(",").replace(",", ""))
        except ValueError:
            continue
        if v not in found:
            found.append(v)
    return found


def sentences(text):
    t = plain(text)
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"`[^`]*`", " CODE ", t)
    t = re.sub(r"\$\$.*?\$\$", " MATH. ", t, flags=re.S)
    t = re.sub(r"\$[^$]*\$", lambda m: " NUMMATH " if re.search(r"(?<![_^{\\A-Za-z])\d", m.group(0)[1:-1]) else " MATH ", t)
    t = REF.sub(" REF ", t)
    t = re.sub(r"^#+ .*$", " ", t, flags=re.M)
    parts = re.split(r"(?<=[.!?])\s+|\n\s*\n|\n\s*[-*]\s+|\n\s*\d+\.\s+", t)
    return [p.strip() for p in parts if len(p.split()) >= 3]


def level(i):
    m = re.match(r"\s*(#+)\s", SRC[i]) if MD(i) else None
    return len(m.group(1)) if m else 0


problems, review = [], []
for i in SHOW:
    print("C%d: %s" % (i, stream(cells[i], "stdout")[:400].replace(chr(10), " / ")))
last = 0
for i, c in enumerate(cells):
    if c["cell_type"] != "code":
        continue
    outs = c.get("outputs", [])
    ec = c.get("execution_count")
    problems += ["error in cell %d: %s" % (i, o.get("ename")) for o in outs if o.get("output_type") == "error"]
    if stream(c, "stderr").strip():
        problems.append("stderr in cell %d: %s" % (i, stream(c, "stderr")[:120].replace(chr(10), " ")))
    if ec is None or ec <= last:
        problems.append("execution count at cell %d: %s after %s" % (i, ec, last))
    else:
        last = ec
    if not SRC[i].strip():
        problems.append("empty code cell %d" % i)
    if any("application/vnd.jupyter.widget-view+json" in o.get("data", {}) for o in outs):
        problems.append("widget output in cell %d" % i)
    if outs and i not in SETUP:
        if i + 1 >= len(cells) or not MD(i + 1):
            problems.append("unexplained output at cell %d" % i)
        else:
            bridge = REF.sub(" ", re.sub(r"^#+ .*$", " ", plain(SRC[i + 1]), flags=re.M))
            have = numbers(stream(c, "stdout"))
            missing = [n for n in numbers(bridge) if n not in have]
            if missing:
                review.append("bridge %d, numbers not in the output above: %s" % (i + 1, missing))
if "widgets" in nb.get("metadata", {}):
    problems.append("widget metadata")
for i, s in enumerate(SRC):
    for m in re.finditer(r'<img src="([^"]+)"(?: width="(\d+)")?', s):
        url, width = m.group(1), m.group(2)
        name = url.rsplit("/", 1)[-1].replace("%20", " ")
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                head, status = r.read(24), r.status
            png = int.from_bytes(head[16:20], "big")
        except Exception as err:
            status, png = str(err)[:40], None
        if status != 200:
            review.append("figure %s (cell %d): %s" % (name, i, status))
        elif width is None or int(width) != png:
            problems.append("figure %s: width %s, PNG %s" % (name, width, png))
    if MD(i) and "<<" in s:
        problems.append("placeholder in cell %d" % i)
    if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", s) or "—" in s or re.search(r"[\U0001F300-\U0001FAFF☀-➿]", s):
        problems.append("control character, em dash or emoji in cell %d" % i)
    if "/home/" in s or re.search(r"\b(?:hf_|sk-|ghp_)[A-Za-z0-9]{20,}", s):
        problems.append("path or token in cell %d" % i)

print("READER CHECKS")
op = [i for i in range(len(cells)) if SRC[i].lstrip().startswith("# Chapter")]
s = SRC[op[0]]
digits = re.findall(r"\d+", re.sub(r"\bPart \d+", " ", s.split(chr(10), 1)[1]))
print("  opening cell: %d words (budget 120), digits besides chapter and part: %s" % (len(s.split()), digits or "none"))
if len(s.split()) > 120 or digits:
    problems.append("opening cell")
blocks, i = [], 0
while i < len(cells):
    if MD(i) and SRC[i].lstrip().startswith("#### Going deeper:"):
        j = i + 1
        while j < len(cells) and not level(j):
            j += 1
        blocks.append((i, j))
        i = j
    else:
        i += 1
gd = {k for a, b in blocks for k in range(a, b)}
main = (chr(10) * 2).join(SRC[i] for i in range(len(cells)) if MD(i) and i not in gd)
words = len(plain(main).split())
sents = sentences(main)
share = sum(1 for x in sents if NUMTOK.search(x)) / max(1, len(sents))
youwe = 1000 * len(YOUWE.findall(plain(main))) / max(1, words)
print("  main path %d words vs chapter %d: ratio %.2f (cut above 1.30)" % (words, YARD["words"], words / YARD["words"]))
print("  sentences with a number: main path %.0f%% vs chapter %.0f%%" % (100 * share, 100 * YARD["share_with_number"]))
print("  you/we per 1,000 words: main path %.1f vs chapter %.1f" % (youwe, YARD["you_we_per_1000"]))
if words > 1.3 * YARD["words"]:
    problems.append("main path over 1.3 x the chapter")
gd_words = len(plain((chr(10) * 2).join(SRC[k] for k in gd if MD(k))).split())
print("  Going deeper: %d blocks, %d words (budget %.0f)" % (len(blocks), gd_words, 0.35 * YARD["words"]))
for a, b in blocks:
    text = (chr(10) * 2).join(SRC[k] for k in range(a, b) if MD(k))
    n, d = len(plain(text).split()), len(re.findall(r"\$\$.+?\$\$", text, flags=re.S))
    print("     block %d: %d words, %d display formulas" % (a, n, d))
    if n > 150 or d > 2:
        problems.append("block %d over budget" % a)
    if b < len(cells) and level(b) >= 4:
        problems.append("block %d is not last in its section" % a)
if gd_words > 0.35 * YARD["words"]:
    problems.append("Going deeper over budget")
if blocks and "optional" not in SRC[blocks[0][0]].lower():
    problems.append("the first block does not say optional")
problems += ["main path mentions Going deeper: cell %d" % i for i in range(len(cells)) if MD(i) and i not in gd and re.search(r"going deeper", SRC[i], re.I)]
starts = [i for i in range(len(cells)) if 1 <= level(i) <= 3] + [len(cells)]
problems += ["two blocks in the section at cell %d" % a for a, b in zip(starts, starts[1:]) if sum(1 for x, _ in blocks if a <= x < b) > 1]
problems += ["cell %d: %d words" % (i, len(plain(SRC[i]).split())) for i in range(len(cells)) if MD(i) and i not in gd and len(plain(SRC[i]).split()) > 250]
for i in range(len(cells)):
    if not MD(i):
        continue
    problems += ["cell %d, three or more numbers: %s" % (i, x[:90]) for x in sentences(SRC[i]) if len(NUMTOK.findall(x)) >= 3]
    bare = re.sub(r"`[^`]*`", " ", SRC[i])
    problems += ["cell %d, scientific notation: %s" % (i, m.group(0)) for m in re.finditer(r"\b\d+(?:\.\d+)?[eE][+-]?\d+\b|\\times\s*10\^", bare)]
    text = plain(bare)
    for pats, what, flags in ((PRODUCTION, "production word", 0), (JUDGE, "judgement on the book", 0), (HYPE, "hype", re.I), (UNSOURCED, "claim without a source", re.I)):
        problems += ["cell %d, %s: %s" % (i, what, m.group(0)) for p in pats for m in re.finditer(p, text, flags)]
    if "<!--" in SRC[i]:
        problems.append("HTML comment in cell %d" % i)
ours = [i for i in range(len(cells)) if not MD(i) and i not in BOOK and i not in SETUP]
print("  code cells: book listings %d, ours %d, setup %d" % (len(BOOK), len(ours), len(SETUP)))
for i in ours:
    n = sum(1 for line in SRC[i].split(chr(10)) if line.strip())
    if n > 15 and not SRC[i].lstrip().startswith("#@title Helper"):
        problems.append("cell %d of ours: %d lines without #@title Helper" % (i, n))
section = []
for i in list(range(len(cells))) + [None]:
    if i is None or level(i):
        book = [j for j in section if j in BOOK]
        problems += ["cell %d of ours stands before the book's listing" % j for j in section if book and j in ours and j < book[0]]
        section = []
    if i is not None:
        section.append(i)
print("REVIEW:")
for r in review:
    print("  " + r)
print("PROBLEMS:", len(problems))
for p in problems:
    print("  " + p)
print("CHECK DONE")
