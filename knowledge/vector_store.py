import faiss
import pickle
import numpy as np
from pathlib import Path


class VectorStore:

    def __init__(self, dimension: int = 384):

        self.index = faiss.IndexFlatL2(dimension)
        self.chunks = []

    def add(self, embeddings, chunks):

        if len(embeddings) == 0:
            raise ValueError(
                "No embeddings generated. KB may be empty."
            )
        embeddings = np.array(embeddings).astype("float32")
        self.index.add(embeddings)
        self.chunks.extend(chunks)

    def save(self, path="storage/vectors"):
        Path(path).mkdir(parents=True, exist_ok=True)
        faiss.write_index(self.index, f"{path}/index.faiss")
        with open(f"{path}/chunks.pkl", "wb") as f:
            pickle.dump(self.chunks, f)

    def load(self, path="storage/vectors"):
        self.index = faiss.read_index(f"{path}/index.faiss")
        with open(f"{path}/chunks.pkl", "rb") as f:
            self.chunks = pickle.load(f)