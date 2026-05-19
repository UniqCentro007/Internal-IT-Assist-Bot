import os
import faiss
import numpy as np
import pickle
from typing import List, Optional

# Compute base paths relative to the package directory
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
INDEX_DIR = os.path.join(BASE_DIR, "vector_store")
INDEX_PATH = os.path.join(INDEX_DIR, "faiss.index")
METADATA_PATH = os.path.join(INDEX_DIR, "metadata.pkl")

# Embedding dimension for the SentenceTransformer model (all-MiniLM-L6-V2)
EMBEDDING_DIMENSION = 384


def _ensure_index():
    global index, metadata_store
    os.makedirs(INDEX_DIR, exist_ok=True)
    if os.path.exists(INDEX_PATH) and os.path.exists(METADATA_PATH):
        index = faiss.read_index(INDEX_PATH)
        with open(METADATA_PATH, "rb") as f:
            metadata_store = pickle.load(f)
    else:
        index = faiss.IndexFlatL2(EMBEDDING_DIMENSION)
        metadata_store = []


_ensure_index()


def add_to_index(embeddings, chunks, filename: Optional[str] = None):
    """Add embeddings and their corresponding text chunks to the FAISS index.

    Args:
        embeddings: List or numpy array of embedding vectors.
        chunks: List of text chunks that correspond to the embeddings.
        filename: Optional source filename for the chunks (used for metadata).
    """
    global metadata_store, index
    vectors = np.array(embeddings).astype("float32")
    if vectors.ndim == 1:
        vectors = np.expand_dims(vectors, 0)

    index.add(vectors)

    for chunk in chunks:
        metadata_store.append({"text": chunk, "source": filename or "uploaded"})

    faiss.write_index(index, INDEX_PATH)
    with open(METADATA_PATH, "wb") as f:
        pickle.dump(metadata_store, f)


def search_index(query_embedding: List[float], top_k: int = 3) -> List[str]:
    """Search the FAISS index for the most similar chunks.

    Args:
        query_embedding: Embedding vector for the query.
        top_k: Number of top results to return.

    Returns:
        List of text chunks that are most similar to the query.
    """
    query_vector = np.array([query_embedding]).astype("float32")
    distances, indices = index.search(query_vector, top_k)
    results = []
    for idx in indices[0]:
        if 0 <= idx < len(metadata_store):
            results.append(metadata_store[idx]["text"])
    return results