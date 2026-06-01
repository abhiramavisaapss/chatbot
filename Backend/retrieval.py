import os
import json
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

from query_expansion import expand_query


# ============================================
# BASE DIRECTORY
# ============================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ============================================
# LOAD EMBEDDING MODEL
# ============================================

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model loaded!")


# ============================================
# LOAD CHUNKS
# ============================================

with open(
    os.path.join(BASE_DIR, "Chunks", "chunks.json"),
    "r",
    encoding="utf-8"
) as file:

    chunks = json.load(file)

print("Chunks loaded!")


# ============================================
# LOAD FAISS INDEX
# ============================================

index = faiss.read_index(
    os.path.join(BASE_DIR, "embeddings", "faiss_index.index")
)

print("FAISS index loaded!")


# ============================================
# RETRIEVAL FUNCTION
# ============================================

def retrieve_chunks(user_query, top_k=3):

    # ----------------------------------------
    # STEP 1: EXPAND QUERY
    # ----------------------------------------

    expanded_query = expand_query(user_query)

    print("\nExpanded Query:")
    print(expanded_query)


    # ----------------------------------------
    # STEP 2: CREATE QUERY EMBEDDING
    # ----------------------------------------

    query_embedding = model.encode(
        [expanded_query]
    )

    query_embedding = np.array(
        query_embedding,
        dtype="float32"
    )


    # ----------------------------------------
    # STEP 3: SEARCH FAISS
    # ----------------------------------------

    distances, indices = index.search(
        query_embedding,
        top_k
    )


    # ----------------------------------------
    # STEP 4: RETRIEVE MATCHING CHUNKS
    # ----------------------------------------

    retrieved_chunks = []

    for idx in indices[0]:

        retrieved_chunks.append(
            chunks[idx]
        )


    return retrieved_chunks


# ============================================
# TESTING MODE
# ============================================

if __name__ == "__main__":

    print("\n========== JamNights Retrieval ==========\n")

    while True:

        query = input("Ask Question: ")

        if query.lower() == "exit":
            break

        results = retrieve_chunks(query)

        print("\n========== TOP RESULTS ==========\n")

        for i, chunk in enumerate(results):

            print(f"\nRESULT {i+1}")
            print("-" * 50)

            print(chunk["chunk_text"])

            print("\n")