import json
import random
import pandas as pd

k = 50000 # reservoir size
random.seed(42)

path = "data/arxiv-metadata-oai-snapshot.json"

def is_paper_cs(paper):
    return paper["categories"].startswith("cs.")

def get_year(paper):
    first_version = paper["versions"][0]
    date=first_version["created"]
    return int(date.split()[3])

def clean(text):
    return " ".join(text.split())


reservoir = []
n = 0 # number of cs papers seen so far
lines = 0

with open(path,encoding="utf-8")as f:
    for i in f:
        paper = json.loads(i)
        lines+=1

        if lines % 200000 == 0:
            print("lines processed :",lines)

        if not  is_paper_cs(paper):
            continue

        n += 1
        record= {"id": paper["id"],
            "title": clean(paper["title"]),
            "abstract": clean(paper["abstract"]),
            "categories": paper["categories"],
            "year": get_year(paper),
            }
        if len(reservoir) < k :
            reservoir.append(record)

        else:
            j = random.randint(1,n)

            if j <= k :
                reservoir[j - 1] = record
        

print("total cs paper =", n)
print("reservoir size =", len(reservoir))
print("first 5 cs paper :")

for r in reservoir[:5]:
    print(r["id"], r["year"], r["title"][:50])

#   df = pd.DataFrame(reservoir)
#   df.to_parquet("data/papers.parquet")
#   print("Saved", len(df), "papers")
#   print(df["year"].value_counts().sort_index())