import numpy as np

from knowledge.embeddings import EmbeddingEngine
class Retriever:

    def __init__(self, vector_store):

        self.vector_store = vector_store
        self.embedder = EmbeddingEngine()

    def retrieve(self, query: str, top_k: int = 5):

        query_embedding = self.embedder.embed([query])

        query_embedding = np.array(query_embedding).astype("float32")

        distances, indices = self.vector_store.index.search(
            query_embedding,
            top_k
        )

        retrieved = []
        for idx in indices[0]:
            if idx < len(self.vector_store.chunks):
                retrieved.append(self.vector_store.chunks[idx])

        return retrieved