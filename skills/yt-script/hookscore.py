#!/usr/bin/env python3
"""hookscore.py - score a YouTube hook before you waste a take on it.

Five properties, 0-100 each, and a verdict that is 60% the mean and 40% the weakest one. The
weakest-link weighting is deliberate: a hook with four strong properties and one dead one is a hook
that leaks at the dead one, and averaging hides that.

    python3 hookscore.py hooks.txt            # one hook per line, ranked
    python3 hookscore.py --hook "one line"    # score a single hook
    python3 hookscore.py --json hooks.txt     # machine-readable

WHAT THIS CAN AND CANNOT TELL YOU. Measured against 74 real short-form hooks (first 15 seconds of
auto-captions, top-8 and bottom-8 by views across five channels): it separates deliberately bad
hooks from real ones well, and it separates a creator's own hits from their own misses barely at
all. Treat a low score as a reason to look again, never a high score as a promise.

TURKISH. A hook that reads as Turkish (see lang.py) is scored against the Turkish lists below
instead of the English ones, on diacritic-folded text so "başarısız" and "basarisiz" match alike.
The weights are the English ones carried over and have NOT been calibrated on Turkish hooks. The
brevity band is narrower (7-18 words) because Turkish packs more into each word.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lang  # noqa: E402
FORMULAS = json.load(open(os.path.join(HERE, "hooks.json")))["hooks"]

FILLER = {"basically","actually","literally","just","really","very","so","kind","sort","like",
          "guys","hey","welcome","today","video","subscribe","channel"}
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","game","changer","secret",
         "powerful","ultimate","best","revolutionary","mind","blowing","unbelievable"}
CONCRETE = re.compile(r"\b(\d[\d,.]*\s?(%|k|m|x|s|m|h)?|\$\d|\d+\s?(second|minute|hour|day|week|month|year)s?)\b", re.I)
YOU = re.compile(r"\b(you|your|you're|youre|yourself)\b", re.I)
STAKE = re.compile(r"\b(lose|lost|wasting|waste|quit|fail|broke|cost|risk|before|stop|never|die|dying|dead)\b", re.I)
CURIOSITY = re.compile(r"\b(why|how|what|which|until|before|but|nobody|almost|except|reason|actually)\b", re.I)

# Turkish lists. Written FOLDED (no diacritics, i for ı) because they are matched against lang.fold().
# Suffixes are allowed where Turkish attaches meaning to the end of the word: "kaybedersin",
# "kaybettiniz" and "kaybetmeyin" all carry the stake.
TR_FILLER = re.compile(r"\b(yani|aslinda|sadece|gercekten|cok|iste|hani|sey|seyi|falan|filan|"
                       r"arkadaslar|merhaba|selam|selamlar|hos|geldiniz|bugun\w*|video\w*|"
                       r"abone\w*|kanal\w*|begen\w*|like)\b")
TR_VAGUE = re.compile(r"\b(inanilmaz|muhtesem|harika|efsane\w*|cilgin\w*|devasa|dev|sir|sirri|"
                      r"sirlari|guclu|nihai|devrim\w*|mukemmel|olaganustu|sasirtici|akil almaz|"
                      r"akil bas\w*|en iyi|super)\b")
TR_CONCRETE = re.compile(r"(%\s?\d[\d,.]*|\byuzde \d+|\b\d[\d,.]*\s?(bin|milyon|milyar|tl|x)\b|"
                         r"\u20ba\s?\d|\b\d+\s?(saniye|sn|dakika|dk|saat|gun|hafta|ay|yil)\w*|"
                         r"\b\d[\d,.]*'?\w*)")
TR_YOU = re.compile(r"\b(sen|sana|seni|senin|sende|senden|seninle|siz|size|sizi|sizin|sizde|sizden|"
                    r"sizinle|kendin|kendini|kendiniz\w*)\b|"
                    r"\b\w+(yorsun|yorsunuz|s[iu]n[iu]z|[rym]s[ae]n|[rym]s[ae]n[iu]z|m[ae]l[iu]s[iu]n|"
                    r"[ae]c[ae]ks[iu]n|m[ae]y[iu]n|m[ae]y[iu]n[iu]z)\b|"
                    # 2nd-person plural possessive: "saniyeniz", "videonuzu", "kanalınızı"
                    r"\b(?!deniz\b|yalniz\b)\w{2,}n[iu]z\w{0,3}\b")
TR_STAKE = re.compile(r"\b(kaybe\w*|kayip\w*|bosa|bosuna|israf\w*|birak\w*|basarisiz\w*|batir\w*|"
                      r"batt\w*|mahv\w*|maliyet\w*|pahaliya|risk\w*|once\w*|dur|durun|asla|hic|"
                      r"bitti|biter|bitecek|kacir\w*|yanlis\w*|hata\w*|\w+meden|\w+madan)\b")
TR_CURIOSITY = re.compile(r"\b(neden|niye|nasil|ne|hangi\w*|ama|fakat|ancak|kimse\w*|neredeyse|"
                          r"disinda|haric|sebeb\w*|sebep\w*|aslinda|meger|kadar|tek)\b")
TR_CLOSED = re.compile(r"\b(cunku|bu yuzden|bu sayede|bu da demek)\b")

def words(t): return re.findall(r"[a-z0-9'%$.]+", t.lower())

def tr_words(t): return re.findall(r"[^\W_][\w'%$.]*", lang.fold(t))

def specificity(t):
    if lang.is_tr(t):
        f = lang.fold(t)
        if not tr_words(t): return 0
        nums = len(TR_CONCRETE.findall(f))
        vague = len(TR_VAGUE.findall(f))
        filler = len(TR_FILLER.findall(f))
    else:
        w = words(t)
        if not w: return 0
        nums = len(CONCRETE.findall(t))
        vague = sum(1 for x in w if x in VAGUE)
        filler = sum(1 for x in w if x in FILLER)
    s = 34 + nums * 22 - vague * 16 - filler * 5
    # proper nouns that are not sentence-initial read as named things
    s += min(18, 6 * sum(1 for x in t.split()[1:] if x[:1].isupper()))
    return max(0, min(100, s))

def address(t):
    rx, f = (TR_YOU, lang.fold) if lang.is_tr(t) else (YOU, str)
    n = len(rx.findall(f(t)))
    first = 30 if rx.search(f(" ".join(t.split()[:6]))) else 0
    return max(0, min(100, 26 + n * 20 + first))

def stakes(t):
    if lang.is_tr(t):
        f = lang.fold(t)
        n, conc = len(TR_STAKE.findall(f)), TR_CONCRETE.search(f)
    else:
        n, conc = len(STAKE.findall(t)), CONCRETE.search(t)
    return max(0, min(100, 22 + n * 26 + (14 if conc else 0)))

def curiosity(t):
    q = 18 if t.strip().endswith("?") else 0
    # a hook that resolves itself has no gap left
    if lang.is_tr(t):
        f = lang.fold(t)
        n = len(TR_CURIOSITY.findall(f))
        closed = -18 if TR_CLOSED.search(f) else 0
    else:
        n = len(CURIOSITY.findall(t))
        closed = -18 if re.search(r"\b(because|so that|which means)\b", t, re.I) else 0
    return max(0, min(100, 24 + n * 17 + q + closed))

def brevity(t):
    # 9-24 words is the band a spoken hook lands in at ~150wpm inside 10 seconds. Turkish says the
    # same thing in fewer, longer words ("kaybediyorsunuz" is "you are losing"), so its band is 7-18.
    tr = lang.is_tr(t)
    n = len(tr_words(t) if tr else words(t))
    lo, hi = (7, 18) if tr else (9, 24)
    if n == 0: return 0
    if lo <= n <= hi: return 100
    if n < lo: return max(30, 100 - (lo - n) * 11)
    return max(10, 100 - (n - hi) * 7)

PROPS = [("SPECIFICITY", specificity), ("ADDRESS", address), ("STAKES", stakes),
         ("CURIOSITY", curiosity), ("BREVITY", brevity)]

def classify(t):
    best, hits = None, 0
    folded = lang.fold(t) if lang.is_tr(t) else None
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, t, re.I))
        if folded is not None:
            n += sum(1 for p in f.get("match_tr", []) if re.search(p, folded))
        if n > hits: best, hits = f, n
    return (best["name"] if best else "Unclassified"), hits

def score(t):
    parts = {n: fn(t) for n, fn in PROPS}
    vals = list(parts.values())
    verdict = round(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals))
    name, hits = classify(t)
    return parts, verdict, name, hits

def band(v): return "STRONG" if v >= 72 else "WORKABLE" if v >= 55 else "WEAK"

def report(t, parts, verdict, name, hits):
    print(f"\n  {t.strip()}")
    print(f"  {'-' * min(72, max(20, len(t.strip())))}")
    for k, v in parts.items():
        print(f"    {k:<12} {v:3d}  {'#' * (v // 5)}")
    print(f"    {'VERDICT':<12} {verdict:3d}  {band(verdict)}")
    print(f"    formula      {name}" + (f"  ({hits} pattern{'s' if hits != 1 else ''} matched)" if hits else "  (no formula matched - that is usually a summary, not a hook)"))
    low = min(parts, key=parts.get)
    print(f"    weakest      {low} - {(FIX_TR if lang.is_tr(t) else FIX)[low]}")

FIX = {
 "SPECIFICITY": "swap one adjective for a number, a name or a date",
 "ADDRESS": "say 'you' in the first six words",
 "STAKES": "name what it costs them to keep doing it the current way",
 "CURIOSITY": "cut the half of the sentence that answers itself",
 "BREVITY": "9 to 24 words. Read it out loud and stop where you run out of breath",
}

FIX_TR = {
 "SPECIFICITY": "bir sıfatı bir sayıyla, bir isimle ya da bir tarihle değiştirin",
 "ADDRESS": "ilk altı kelimede izleyiciye 'sen' ya da 'siz' diye seslenin",
 "STAKES": "bugünkü yöntemle devam etmenin onlara neye mal olduğunu söyleyin",
 "CURIOSITY": "cümlenin kendi sorusunu cevaplayan yarısını atın",
 "BREVITY": "7 ile 18 kelime. Sesli okuyun ve nefesinizin bittiği yerde durun",
}

def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    if "--hook" in a:
        lines = [a[a.index("--hook") + 1]]
    elif a and os.path.exists(a[0]):
        lines = [l for l in open(a[0]).read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1 if not a else 0)
    out = []
    for t in lines:
        parts, verdict, name, hits = score(t)
        out.append({"hook": t.strip(), "properties": parts, "verdict": verdict,
                    "band": band(verdict), "formula": name, "matched": hits})
    out.sort(key=lambda r: -r["verdict"])
    if as_json:
        print(json.dumps([{k: v for k, v in r.items() if k != "matched"} for r in out], indent=1)); return
    for r in out:
        report(r["hook"], r["properties"], r["verdict"], r["formula"], r["matched"])
    if len(out) > 1:
        print(f"\n  winner: {out[0]['hook'].strip()}  ({out[0]['verdict']}, {out[0]['band']})\n")

if __name__ == "__main__":
    main()
