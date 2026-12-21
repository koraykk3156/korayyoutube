#!/usr/bin/env python3
"""title.py - lint a YouTube title and thumbnail pairing before you publish it.

    python3 title.py --title "..." --thumb "AI RAN IT"
    python3 title.py titles.txt            # one per line, ranked
    python3 title.py --title "..." --json

The pairing is the unit, not the title. A title that repeats the thumbnail text wastes half the
click surface, and that is the single most common mistake this checks for.

Length: YouTube truncates around 60 characters on desktop search and around 40 on a mobile home
feed. Both limits are reported because they are different failures - a desktop truncation loses the
tail, a mobile one can lose the subject.

Turkish titles (see ../yt-script/lang.py) are checked against Turkish vague-word and filler lists,
and the title/thumbnail duplicate check compares five-letter stems, so "kanal" on the thumbnail and
"Kanalını" in the title count as the same word.
"""
import json, re, sys, os
# Shared files are looked up next to this script first (a standalone Claude.ai bundle carries
# its own copies), then in the sibling skill folder (the repository layout).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "yt-script"))
import lang  # noqa: E402

DESKTOP, MOBILE, HARD = 60, 40, 100
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","ultimate","best","powerful",
         "secret","revolutionary","mindblowing","epic","perfect","complete","everything"}
STOP = {"the","a","an","of","for","to","in","on","and","or","is","are","with","your","you","my","i",
        "this","that","it","how","what","why"}

# Turkish, folded (no diacritics, i for ı) - matched against lang.words().
TR_VAGUE = {"inanilmaz","muhtesem","harika","efsane","efsanevi","cilgin","cilgince","devasa","dev",
            "sir","sirri","sirlari","guclu","nihai","devrim","devrimsel","mukemmel","olaganustu",
            "sasirtici","super","epik","eksiksiz","herseyi","hersey"}
TR_STOP = {"bu","su","o","bir","ve","ile","icin","de","da","mi","mu","ne","nasil","neden","niye",
           "sen","siz","ben","biz","senin","sizin","benim","bizim","sana","size","gibi","en","daha",
           "cok","her","ama","ya","veya"}

def words(t): return re.findall(r"[a-z0-9']+", t.lower())

def tr_check(t, thumb, issues, good):
    """The Turkish versions of the three word-list checks. Replaces the English ones, not adds to."""
    w = lang.words(t)
    v = [x for x in w if x in TR_VAGUE]
    if v: issues.append(("vague", f"{', '.join(sorted(set(v)))} - bir sayı, bir isim ya da bir tarihle değiştirin"))
    if not [x for x in w[:3] if x not in TR_STOP]:
        issues.append(("front-load", "ilk üç kelime dolgu - konuyu başa alın"))
    if thumb:
        tw = {lang.stem(x) for x in w if x not in TR_STOP and len(x) > 2}
        hw = {lang.stem(x) for x in lang.words(thumb) if x not in TR_STOP and len(x) > 2}
        shared = tw & hw
        if shared:
            issues.append(("duplicate", f"küçük resim başlığı tekrarlıyor ({', '.join(sorted(shared))}...) - "
                                        "küçük resim başlığın söylemediğini söylemeli"))
        else:
            good.append("thumbnail and title carry different words")
        if len(lang.words(thumb)) > 4:
            issues.append(("thumb-length", f"küçük resimde {len(lang.words(thumb))} kelime - feed boyutunda sınır üç"))

def check(title, thumb=None):
    t = title.strip()
    n = len(t)
    issues, good = [], []
    if n > HARD: issues.append(("length", f"{n} characters - YouTube's hard limit is {HARD}"))
    elif n > DESKTOP: issues.append(("length", f"{n} characters - desktop search cuts near {DESKTOP}"))
    else: good.append(f"{n} characters, inside the {DESKTOP}-character desktop cut")
    if n > MOBILE:
        head = t[:MOBILE].rsplit(" ", 1)[0]
        issues.append(("mobile", f'a mobile feed shows about "{head}..." - check the subject survives'))
    caps = [w for w in t.split() if len(w) > 2 and w.isupper()]
    if len(caps) > 2: issues.append(("shouting", f"{len(caps)} all-caps words - two is the ceiling before it reads as spam"))
    elif caps: good.append(f"{len(caps)} all-caps word for emphasis")
    tr = lang.is_tr(t)
    v = [] if tr else [w for w in words(t) if w in VAGUE]
    if v: issues.append(("vague", f"{', '.join(sorted(set(v)))} - swap for a number, a name or a date"))
    nums = re.findall(r"\d[\d,.]*%?", t)
    if nums: good.append(f"carries a concrete figure ({', '.join(nums[:3])})")
    else: issues.append(("no-number", "no number, date or name - the most reliable single fix"))
    if t.endswith("?"): good.append("open question in the title")
    if tr:
        tr_check(t, thumb, issues, good)
        thumb = None
    front = [w for w in words(t)[:3] if w not in STOP]
    if not tr and not front: issues.append(("front-load", "the first three words are all filler - move the subject forward"))
    if thumb:
        tw, hw = set(words(t)) - STOP, set(words(thumb)) - STOP
        shared = tw & hw
        if shared:
            issues.append(("duplicate", f"thumbnail repeats the title on {', '.join(sorted(shared))} - "
                                        "the thumbnail should say what the title does not"))
        else:
            good.append("thumbnail and title carry different words")
        if len(words(thumb)) > 4:
            issues.append(("thumb-length", f"{len(words(thumb))} words on the thumbnail - three is the ceiling at feed size"))
    score = max(0, min(100, 100 - 14 * len(issues) + 4 * len(good)))
    return {"title": t, "chars": n, "score": score, "issues": issues, "good": good}

def show(r):
    print(f'\n  "{r["title"]}"')
    print(f"  {r['chars']} chars   score {r['score']}/100")
    for k, m in r["issues"]: print(f"    x  {k:<12} {m}")
    for m in r["good"]:      print(f"    ok              {m}")

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    thumb = a[a.index("--thumb") + 1] if "--thumb" in a else None
    if "--title" in a:
        rows = [check(a[a.index("--title") + 1], thumb)]
    elif a and os.path.exists(a[0]):
        rows = [check(l, thumb) for l in open(a[0]).read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1)
    rows.sort(key=lambda r: -r["score"])
    if as_json: print(json.dumps(rows, indent=1)); return
    for r in rows: show(r)
    print()

if __name__ == "__main__":
    main()
