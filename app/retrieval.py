import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


class SHLRetriever:
    def __init__(self, catalog_df):
        self.catalog_df = catalog_df

        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        self.documents = (
            catalog_df["name"] + " " +
            catalog_df["description"] + " " +
            catalog_df["skills"]
        ).tolist()

        embeddings = self.model.encode(self.documents)

        self.index = faiss.IndexFlatL2(embeddings.shape[1])
        self.index.add(np.array(embeddings, dtype=np.float32))

    def search(self, query, k=5):
        query_embedding = self.model.encode([query])

        distances, indices = self.index.search(
            np.array(query_embedding, dtype=np.float32),
            k
        )

        results = []

        for idx in indices[0]:
            row = self.catalog_df.iloc[idx]

            results.append({
                "name": row["name"],
                "url": row["url"],
                "test_type": row["test_type"],
                "description": row["description"]
            })

        return results