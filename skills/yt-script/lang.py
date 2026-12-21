"""lang.py - the small amount of language handling the tools share.

Every tool in this pack was written against English. Turkish breaks it in three quiet ways, and this
module exists to fix those three and nothing more:

  1. `[a-z]` regexes drop ç ğ ı ö ş ü, so "şöyle" becomes "yle" and "kısa" becomes "k" "sa".
  2. Python's lower() is not Turkish-aware: "I".lower() is "i", not "ı", and "İ".lower() is "i"
     plus a combining dot. Word lists then fail to match on capitalised words.
  3. Turkish is agglutinative. "kanal", "kanalın", "kanalımı" are one word to a viewer and three
     to a set intersection.

fold() solves 1 and 2 for MATCHING: it lowercases Turkish-correctly and then strips the six Turkish
diacritics, so a word list written once in plain ASCII matches both "Başarısız" and "basarisiz"
(people type both). It is never used for anything a human reads.

stem() solves 3 crudely: the first five characters of the folded word. Fixed-prefix truncation is a
well-known baseline for Turkish retrieval and it is good enough to tell that "kanalın" and
"kanalımı" are the same thing. It is not a morphological analyser.

is_tr() decides which word lists a tool uses. English text is scored exactly as before.
"""
import re

_TR_CHARS = set("çğıöşüÇĞİÖŞÜ")
_FOLD = str.maketrans("çğıöşüâîû", "cgiosuaiu")

# Short, common function words. Folded, so "için" is "icin".
_TR_WORDS = {"bir", "ve", "bu", "su", "icin", "ile", "de", "da", "ne", "nasil", "neden", "niye",
             "ama", "cok", "gibi", "daha", "en", "mi", "mu", "sen", "siz", "ben", "biz", "var",
             "yok", "olarak", "kadar", "sonra", "once", "her", "hic", "degil", "sana", "size",
             "artik", "simdi", "bunu", "seni", "sizi", "kanal", "kanalin", "abone"}
_EN_WORDS = {"the", "a", "an", "to", "and", "you", "is", "of", "in", "this", "that", "it", "i",
             "your", "are", "for", "with", "on", "my", "what", "how", "why"}


def tr_lower(t):
    """Lowercase with Turkish dotted/dotless i. For display."""
    return t.replace("I", "ı").replace("İ", "i").lower()


def tr_title(w):
    """Capitalise one word the Turkish way: i -> İ, ı -> I."""
    if not w: return w
    head = {"i": "İ", "ı": "I"}.get(w[0], w[0].upper())
    return head + w[1:]


def fold(t):
    """Turkish-aware lowercase, then strip diacritics. For matching only, never for display."""
    return t.replace("İ", "i").replace("I", "i").lower().translate(_FOLD)


def words(t):
    """Folded word tokens, Unicode-safe."""
    return re.findall(r"[^\W_]+(?:'[^\W_]+)?", fold(t))


def stem(w):
    return w[:5]


def is_tr(t):
    """True when the text reads as Turkish. Any Turkish letter decides it; otherwise function words."""
    if any(c in _TR_CHARS for c in t):
        return True
    w = words(t)
    tr = sum(1 for x in w if x in _TR_WORDS)
    en = sum(1 for x in w if x in _EN_WORDS)
    return tr >= 2 and tr > en or (tr >= 1 and en == 0)
