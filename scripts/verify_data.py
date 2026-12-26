import pandas as pd
import json

df =pd.read_parquet("data/papers.parquet")

print(df.shape)
print(df.sample(5,random_state = 1)[["id", "year", "title"]])

row = df [df["id"]=="2611.37741"]
print(row.iloc[0].to_dict())

with open("data/arxiv-metadata-oai-snapshot.json", encoding="utf-8") as f:
    for line in f:
        paper = json.loads(line)
        if paper["id"] == "2611.37741":
            print(paper["update_date"])
            print(paper["versions"])
            break