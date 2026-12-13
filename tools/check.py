#!/usr/bin/env python3
"""Mechanical checks (and the eval log) for the Даскал AI package. Run from the repository root.

Usage: python3 tools/check.py [BASE_REF]
BASE_REF (for example origin/main) turns on the version and CHANGELOG checks:
they and the eval-log check apply only when something under daskal/ differs from BASE_REF.
"""
import hashlib, json, os, re, stat, subprocess, sys, zipfile

PKG = "daskal"
SKILL = f"{PKG}/skills/daskal/SKILL.md"
PLUGIN = f"{PKG}/.claude-plugin/plugin.json"
ZIP = "download/daskal.zip"
SCRIPT_EXT = {".py", ".sh", ".bash", ".js", ".mjs", ".cjs", ".ts", ".rb", ".pl", ".php", ".ps1", ".bat", ".cmd", ".exe"}
DESC_LIMIT = 1024

failures = []
def ok(msg): print(f"PASS  {msg}")
def fail(msg): print(f"FAIL  {msg}"); failures.append(msg)

def version_tuple(v): return tuple(int(x) for x in v.split("."))

# 1. Description length
text = open(SKILL, encoding="utf-8").read()
m = re.search(r"^description:\s*(.*)$", text, re.M)
desc = m.group(1).strip().strip('"') if m else ""
n = len(desc)
(ok if 0 < n <= DESC_LIMIT else fail)(f"SKILL.md description: {n} / {DESC_LIMIT} characters")

# 2. No scripts in the package
bad = []
for root, _, files in os.walk(PKG):
    for f in files:
        p = os.path.join(root, f)
        if os.path.splitext(f)[1].lower() in SCRIPT_EXT:
            bad.append(f"{p} (extension)")
            continue
        with open(p, "rb") as fh:
            if fh.read(2) == b"#!":
                bad.append(f"{p} (starts with #!)")
        if os.stat(p).st_mode & (stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH):
            bad.append(f"{p} (executable bit)")
(fail(f"package contains scripts: {', '.join(bad)}") if bad else ok("no scripts or #! files in the package"))

# 3. Zip matches the folder
def sha(b): return hashlib.sha256(b).hexdigest()
folder = {}
for root, _, files in os.walk(PKG):
    for f in files:
        if f == ".DS_Store" or f.endswith(".pyc"): continue
        p = os.path.join(root, f)
        folder[os.path.relpath(p, PKG).replace(os.sep, "/")] = sha(open(p, "rb").read())
with zipfile.ZipFile(ZIP) as z:
    zipped = {i.filename: sha(z.read(i)) for i in z.infolist() if not i.is_dir()}
missing = sorted(set(folder) - set(zipped))
extra = sorted(set(zipped) - set(folder))
changed = sorted(k for k in set(folder) & set(zipped) if folder[k] != zipped[k])
if missing or extra or changed:
    fail("download/daskal.zip is out of date (run tools/build-zip.sh): "
         + "; ".join(x for x in [f"missing {missing}" if missing else "", f"extra {extra}" if extra else "", f"changed {changed}" if changed else ""] if x))
else:
    ok(f"download/daskal.zip matches daskal/ ({len(folder)} files)")

# 4. Version and CHANGELOG (only when the package changed)
version = json.load(open(PLUGIN, encoding="utf-8"))["version"]
base = sys.argv[1] if len(sys.argv) > 1 else None
if base:
    diff = subprocess.run(["git", "diff", "--name-only", base, "--", PKG], capture_output=True, text=True, check=True).stdout.split()
    if not diff:
        ok(f"package unchanged against {base}: version and CHANGELOG checks skipped")
    else:
        base_version = json.loads(subprocess.run(["git", "show", f"{base}:{PLUGIN}"], capture_output=True, text=True, check=True).stdout)["version"]
        if version_tuple(version) > version_tuple(base_version):
            ok(f"version {version} is higher than {base_version} on {base}")
        else:
            fail(f"version {version} must be higher than {base_version} on {base}, because {len(diff)} package file(s) changed")
        changelog = open("CHANGELOG.md", encoding="utf-8").read()
        (ok if re.search(rf"^## {re.escape(version)} \(", changelog, re.M) else fail)(f"CHANGELOG.md has an entry for {version}")
        # Eval log: rows for this version exist and every one ends in PASS
        rows = []
        for line in open("evals.md", encoding="utf-8"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 6 and cells[1] == version:
                rows.append(cells)
        failed = [f"case {c[3]}: {c[4]}" for c in rows if not c[4].endswith("PASS")]
        if not rows:
            fail(f"evals.md has no run-log rows for {version}: run the affected cases and log them")
        elif failed:
            fail(f"evals.md has failing rows for {version}: {', '.join(failed)}")
        else:
            ok(f"evals.md: {len(rows)} run-log row(s) for {version}, all PASS")
else:
    print(f"SKIP  version and CHANGELOG checks (no base ref given); version is {version}")

print()
print(f"{len(failures)} check(s) failed" if failures else "All checks passed")
sys.exit(1 if failures else 0)
