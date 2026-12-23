import sys
sys.path.insert(0, "src")
from data_loader import load_transcripts, load_metadata, check_format

docs = load_transcripts()
meta = load_metadata()
print("transcripts:", len(docs), "| metadata rows:", len(meta))
print("missing from metadata:", set(docs) - {r["transcript_id"] for r in meta})
print("format problems:", check_format(docs))
words = [sum(len(l.split(":", 1)[1].split()) for l in t.splitlines() if ":" in l) for t in docs.values()]
print("words: total", sum(words), "| average", sum(words) // max(len(words), 1))