import csv, pathlib, re

DATA = pathlib.Path("data")

def load_transcripts(folder="raw"):
    """Return {transcript_id: text}."""
    return {f.stem: f.read_text(encoding="utf-8")
            for f in sorted((DATA / folder).glob("*.txt"))}

def load_metadata():
    with open(DATA / "metadata.csv", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def load_reference(tid):
    p = DATA / "references" / f"{tid}_summary.txt"
    return p.read_text(encoding="utf-8").strip() if p.exists() else None

def load_actions(tid):
    p = DATA / "references" / f"{tid}_actions.txt"
    if not p.exists():
        return None
    return [l for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]

def check_format(docs):
    """Print any line not in 'speaker: speech' format. Returns the number of bad lines."""
    bad = 0
    for tid, text in docs.items():
        for i, line in enumerate(text.splitlines(), 1):
            if line.strip() and not re.match(r"^[^:]{1,30}:\s*\S", line):
                print(f"{tid} line {i}: {line[:50]}")
                bad += 1
    return bad