import json

with open("data/arxiv-metadata-oai-snapshot.json", encoding="utf-8") as f:
    for _ in range(10):
        paper = json.loads(f.readline())
        print(paper["id"], "|", repr(paper["categories"]), "|", paper["title"][:50])

primary = paper["categories"].split()[0]
is_cs = primary.startswith("cs.")
