#!/usr/bin/env python3
"""chapters.py - YouTube chapters from a timestamped transcript.

    python3 chapters.py transcript.srt            # or .vtt / whisper .json
    python3 chapters.py transcript.srt --target 8 --json

Prints a description block you can paste straight under a video. YouTube's own rules, enforced here
rather than assumed: the list must start at 00:00, needs at least three entries, and each chapter
must be at least 10 seconds long. A block that breaks any of those silently does not become
chapters, which is why this checks instead of trusting.

Boundaries come from the gaps - the pauses you actually took between sections - scored by how long
the pause was and how much the vocabulary changes across it. It is a first draft you retitle, not a
summariser.

A Turkish transcript (see ../yt-script/lang.py) uses a Turkish stopword list and compares five-letter
stems across each pause, because "kanal", "kanalın" and "kanalımı" are one topic, not three. Draft
titles keep their Turkish letters.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
# Shared files are looked up next to this script first (a standalone Claude.ai bundle carries
# its own copies), then in the sibling skill folder (the repository layout).
sys.path.insert(0, HERE)
sys.path.append(os.path.join(HERE, "..", "yt-edit"))
sys.path.append(os.path.join(HERE, "..", "yt-script"))
from deadair import load, parse_ts  # noqa: E402  (same parser, one implementation)
import lang  # noqa: E402

STOP = set("the a an of for to in on and or is are was were be been with this that it as at by from "
           "you your i my we our they them he she but so if then than there here what which who how "
           "when where why not no yes do does did just really very like about into over out up down "
           "can could will would should have has had get got make made go going went one two".split())

# Folded (no diacritics, i for ı), matched against lang.words().
TR_STOP = set("bir ve bu su o ile icin de da ki mi mu ne nasil neden niye ama fakat ancak veya ya "
              "gibi kadar daha cok en cok az her hic hep sonra once simdi artik yani iste hani sey "
              "olarak olan oldu olur olsun olmak oluyor var yok degil evet hayir ben sen siz biz "
              "onlar bunu bunun buna bunlar sunu onu onun ona benim senin sizin bizim kendi yapmak "
              "yaptim yapiyoruz yapacagiz etmek ediyor bakalim diye dedim diyor gerek lazim tamam "
              "zaman burada orada boyle soyle oyle aslinda gercekten sadece bile bazi butun tum "
              "arkadaslar video videoda bugun yarin dun".split())

TR = False  # set once per transcript in main(); keywords() reads it

def keywords(text):
    if not TR:
        return {w for w in re.findall(r"[a-z']{4,}", text.lower()) if w not in STOP}
    return {lang.stem(w) for w in lang.words(text) if len(w) >= 4 and w not in TR_STOP}

def tr_title_words(text):
    """Draft-title words for Turkish: the commonest stems, each shown as its first surface form."""
    seen, count = {}, {}
    for raw in re.findall(r"[^\W\d_]+", text):
        f = lang.fold(raw)
        if len(f) < 4 or f in TR_STOP: continue
        k = lang.stem(f)
        seen.setdefault(k, lang.tr_lower(raw))
        count[k] = count.get(k, 0) + 1
    top = sorted(count, key=lambda k: -count[k])[:3]
    return [lang.tr_title(seen[k]) for k in top]

def mmss(t):
    t = int(t); h, m, s = t // 3600, (t % 3600) // 60, t % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    target = int(a[a.index("--target") + 1]) if "--target" in a else 7
    a = [x for x in a if not x.startswith("--") and not x.isdigit()]
    if not a or not os.path.exists(a[0]): print(__doc__); sys.exit(1)
    cues = load(a[0])
    if len(cues) < 6: print("too few cues to chapter"); sys.exit(1)
    global TR
    TR = lang.is_tr(" ".join(c[2] for c in cues))
    dur = cues[-1][1]
    cand = []
    for i in range(1, len(cues)):
        gap = cues[i][0] - cues[i - 1][1]
        before = " ".join(c[2] for c in cues[max(0, i - 12):i])
        after = " ".join(c[2] for c in cues[i:i + 12])
        kb, ka = keywords(before), keywords(after)
        shift = 1 - (len(kb & ka) / len(kb | ka)) if (kb | ka) else 0
        cand.append((gap * 1.6 + shift * 3.2, cues[i][0], i))
    cand.sort(reverse=True)
    picked, MIN = [0.0], 10.0
    for _, t, i in cand:
        if len(picked) >= target: break
        if all(abs(t - p) >= MIN for p in picked) and dur - t >= MIN:
            picked.append(t)
    picked.sort()
    chapters = []
    for n, t in enumerate(picked):
        end = picked[n + 1] if n + 1 < len(picked) else dur
        text = " ".join(c[2] for c in cues if c[0] >= t and c[1] <= end)
        if TR:
            title = " ".join(tr_title_words(text)) or "Bölüm"
        else:
            kw = [w for w in keywords(text)]
            kw.sort(key=lambda w: -text.lower().count(w))
            title = " ".join(w.capitalize() for w in kw[:3]) or "Section"
        chapters.append({"start": round(t, 2), "label": mmss(t), "draft_title": title,
                         "seconds": round(end - t, 2)})
    ok = len(chapters) >= 3 and chapters[0]["start"] == 0 and all(c["seconds"] >= MIN for c in chapters)
    if as_json:
        print(json.dumps({"valid": ok, "chapters": chapters}, indent=1)); return
    print()
    for c in chapters: print(f"  {c['label']} {c['draft_title']}")
    print(f"\n  {len(chapters)} chapters"
          f"{'' if ok else '  -- INVALID: YouTube needs 3+, a 00:00 first entry and 10s minimum each'}")
    print("  Retitle every line before pasting. These are the topic words, not your words.\n")

if __name__ == "__main__":
    main()
