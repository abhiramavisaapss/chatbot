import faiss
import numpy as np


# ============================================
# LOAD EMBEDDINGS
# ============================================

embeddings = np.load(
    "../embeddings/embeddings.npy"
)

print("Embeddings loaded successfully!")


# ============================================
# CONVERT TO FLOAT32
# ============================================

embeddings = embeddings.astype("float32")


# ============================================
# CREATE FAISS INDEX
# ============================================

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

print("FAISS index created successfully!")


# ============================================
# SAVE FAISS INDEX
# ============================================

faiss.write_index(
    index,
    "../embeddings/faiss_index.index"
)

print("FAISS vector database saved!")