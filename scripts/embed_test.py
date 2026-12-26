from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "How do vaccines train the immune system?",
    "Immunization teaches the body's defenses to recognize pathogens.",
    "Best pizza places in Hyderabad",
    ]

vecs = model.encode(sentences, normalize_embeddings=True)

print(vecs.shape)
print("sentence 0 vs 1 :", vecs[0] @ vecs[1])
print("sentence 0 vs 2 :", vecs[0] @ vecs[2])