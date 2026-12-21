#!/usr/bin/env python3
"""build_claude_ai.py - build one standalone ZIP per skill for upload to Claude.ai.

    python3 scripts/build_claude_ai.py            # writes dist/claude-ai/<skill>.zip

In this repository the tools share files across skill folders: lang.py and hooks.json live in
yt-script, deadair.py in yt-edit, and some skills call another skill's tool by a ../ path. Claude.ai
uploads each skill on its own, so those ../ paths point at nothing there. This script copies every
shared file a skill needs INTO that skill's ZIP and rewrites the ../yt-*/ paths in its SKILL.md to
the local copy. The tools already look next to themselves first, so they run unchanged.

The repository stays the single source: edit the files under skills/, then run this again. The ZIPs
are byte-for-byte reproducible (fixed timestamps, sorted entries), so an unchanged skill produces an
unchanged ZIP and the diff only shows what really moved.
"""
import os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
OUT = os.path.join(ROOT, "dist", "claude-ai")

# Files each skill needs from other skill folders. Keep this in step with the imports.
SHARED = {
    "yt-package":   ["yt-script/lang.py"],
    "yt-edit":      ["yt-script/lang.py"],
    "yt-chapters":  ["yt-edit/deadair.py", "yt-script/lang.py"],
    "yt-retention": ["yt-edit/deadair.py", "yt-script/lang.py"],
    "yt-viral":     ["yt-script/hooks.json", "yt-script/lang.py"],
    "yt-shorts":    ["yt-script/hookscore.py", "yt-script/hooks.json", "yt-script/lang.py"],
    "yt-audit":     ["yt-script/hookscore.py", "yt-script/hooks.json", "yt-script/lang.py",
                     "yt-package/title.py"],
}
STAMP = (2026, 1, 1, 0, 0, 0)
SKIP = re.compile(r"(__pycache__|\.pyc$|\.DS_Store$)")


def add(z, arc, data):
    info = zipfile.ZipInfo(arc, STAMP)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    z.writestr(info, data)


def build(skill):
    src = os.path.join(SKILLS, skill)
    files = {}
    for name in sorted(os.listdir(src)):
        p = os.path.join(src, name)
        if os.path.isfile(p) and not SKIP.search(name):
            files[name] = open(p, "rb").read()
    for rel in SHARED.get(skill, []):
        name = os.path.basename(rel)
        if name in files:
            sys.exit(f"{skill}: {name} exists in the folder and in SHARED - pick one")
        files[name] = open(os.path.join(SKILLS, rel), "rb").read()
    md = files["SKILL.md"].decode("utf-8")
    md = re.sub(r"\.\./yt-[a-z]+/", "", md)
    left = re.findall(r"\.\./\S+", md)
    if left:
        sys.exit(f"{skill}: SKILL.md still points outside the bundle: {left}")
    files["SKILL.md"] = md.encode("utf-8")
    path = os.path.join(OUT, f"{skill}.zip")
    with zipfile.ZipFile(path, "w") as z:
        for name in sorted(files):
            add(z, f"{skill}/{name}", files[name])
    return path, sorted(files)


def main():
    os.makedirs(OUT, exist_ok=True)
    skills = sorted(d for d in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, d, "SKILL.md")))
    for s in skills:
        path, names = build(s)
        print(f"  {os.path.relpath(path, ROOT):<32} {', '.join(names)}")
    print(f"\n  {len(skills)} skills built. Upload each ZIP separately in Claude.ai.")


if __name__ == "__main__":
    main()
