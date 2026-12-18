#!/usr/bin/env python3
"""Rebuilds index.json from skills/*/SKILL.md and checks every skill. Run before committing."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATEGORIES = {"product", "design", "development", "quality", "security", "operations", "daily", "other"}
MAX_FILE = 256 * 1024
MAX_FILES = 40


def fail(msg):
    print("error:", msg, file=sys.stderr)
    sys.exit(1)


def front(text, where):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        fail(f"{where}: no frontmatter")
    out = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        v = v.strip()
        # Values are JSON-quoted strings (valid YAML), so a colon or a # inside can't break the frontmatter.
        if k.strip() == "description":
            try:
                v = json.loads(v)
            except Exception:
                fail(f"{where}: put the description in double quotes")
            if not isinstance(v, str):
                fail(f"{where}: the description must be a quoted string")
        out[k.strip()] = v
    return out


old = {}
try:
    old = {s["id"]: s for s in json.load(open(os.path.join(ROOT, "index.json")))["skills"]}
except Exception:
    pass

skills = []
for sid in sorted(os.listdir(os.path.join(ROOT, "skills"))):
    folder = os.path.join(ROOT, "skills", sid)
    if not os.path.isdir(folder):
        continue
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", sid):
        fail(f"{sid}: folder name must be lowercase letters, digits and hyphens")
    path = os.path.join(folder, "SKILL.md")
    if not os.path.isfile(path):
        fail(f"{sid}: no SKILL.md")
    fm = front(open(path, encoding="utf-8").read(), sid)
    if fm.get("name") != sid:
        fail(f"{sid}: frontmatter name must equal the folder name")
    if not fm.get("description"):
        fail(f"{sid}: frontmatter needs a description")
    files = []
    for base, dirs, names in os.walk(folder):
        for n in names:
            full = os.path.join(base, n)
            rel = os.path.relpath(full, folder).replace(os.sep, "/")
            if os.path.islink(full):
                fail(f"{sid}/{rel}: links are not allowed")
            if os.path.getsize(full) > MAX_FILE:
                fail(f"{sid}/{rel}: over {MAX_FILE} bytes")
            files.append(rel)
    if len(files) > MAX_FILES:
        fail(f"{sid}: more than {MAX_FILES} files")
    meta = old.get(sid, {})
    category = meta.get("category", "development")
    if category not in CATEGORIES:
        fail(f"{sid}: category must be one of {sorted(CATEGORIES)}")
    skills.append({"id": sid, "category": category, "description": fm["description"],
                   "version": meta.get("version", 1), "author": meta.get("author", "community"),
                   "files": sorted(files)})

with open(os.path.join(ROOT, "index.json"), "w", encoding="utf-8") as f:
    json.dump({"version": 1, "skills": skills}, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(f"{len(skills)} skills")
