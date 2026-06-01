import json
import numpy as np
from sentence_transformers import SentenceTransformer


# ============================================
# LOAD EMBEDDING MODEL
# ============================================

print("Loading embedding model...")

model = SentenceTransformer("BAAI/bge-m3")

print("Model loaded successfully!")


# ============================================
# FILE PATHS
# ============================================

DATA_PATH = "../Data/chatbot-data.json"

CHUNKS_PATH = "../Chunks/chunks.json"

EMBEDDINGS_PATH = "../embeddings/embeddings.npy"


# ============================================
# LOAD JSON DATA
# ============================================

with open(DATA_PATH, "r", encoding="utf-8") as file:
    data = json.load(file)


# ============================================
# CREATE CHUNKS
# ============================================

chunks = []

for section in data["sections"]:

    for item in section["content"]:

        chunk_text = ""

        # Add heading
        chunk_text += item.get("heading", "") + "\n\n"

        # Add paragraph
        chunk_text += item.get("paragraph", "") + "\n\n"

        # Add FAQ variations
        possible_questions = item.get(
            "possible_user_questions", []
        )

        if possible_questions:

            chunk_text += "Possible Questions:\n"

            for question in possible_questions:
                chunk_text += f"- {question}\n"

        # Create chunk object
        chunk = {
            "section_id": section.get("section_id"),
            "section_title": section.get("section_title"),
            "content_id": item.get("content_id"),
            "chunk_text": chunk_text,
            "metadata": item.get("metadata", {}),
            "semantic_tags": item.get(
                "semantic_tags", []
            )
        }

        chunks.append(chunk)


print(f"\nTotal Chunks Created: {len(chunks)}")


# ============================================
# SAVE CHUNKS
# ============================================

with open(CHUNKS_PATH, "w", encoding="utf-8") as file:
    json.dump(chunks, file, indent=4)


print("Chunks saved successfully!")


# ============================================
# GENERATE EMBEDDINGS
# ============================================

texts = [chunk["chunk_text"] for chunk in chunks]

print("\nGenerating embeddings...")

embeddings = model.encode(
    texts,
    show_progress_bar=True
)

print("Embeddings generated!")


# ============================================
# SAVE EMBEDDINGS
# ============================================

np.save(EMBEDDINGS_PATH, embeddings)

print("Embeddings saved successfully!")

print("\nPROCESS COMPLETED SUCCESSFULLY!")