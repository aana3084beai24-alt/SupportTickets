import numpy as np
from fastembed import TextEmbedding
from sentence_transformers import SentenceTransformer

text = "printer is not working"

fast = np.array(list(TextEmbedding("sentence-transformers/all-MiniLM-L6-v2").embed([text])))[0]
local = SentenceTransformer("models/all-MiniLM-L6-v2").encode([text])[0]

print("fastembed shape:", fast.shape)   # should be (384,)
cos = np.dot(fast, local) / (np.linalg.norm(fast) * np.linalg.norm(local))
print("similarity to your local model:", cos)   # should be about 1.0