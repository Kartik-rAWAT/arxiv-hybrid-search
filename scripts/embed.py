import time 

import numpy as np 
import pandas as pd
from sentence_transformers import SentenceTransformer

N = 500 # temporary test size

fyjfyj

df = pd.read_parquet("data/papers.parquet")
df= df.head(N)

model = SentenceTransformer("all-MiniLM-L6-v2")

start=time.time()
vecs = model.encode(texts , batch_size=64,normalize_embeddings=True,show_progress_bar=True)
elapsed = time.time()- start

print("shape:", vecs.shape)
print("seconds:", round(elapsed,1))
print("paper per secs:",round(N/elapsed,1))
print("predicted time for 50,000 (minutes):", round(50_000 /(N / elapsed) / 60 , 1))