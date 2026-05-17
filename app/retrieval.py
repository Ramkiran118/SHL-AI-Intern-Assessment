import pandas as pd

class SHLRetriever:
    def __init__(self, csv_path="data/shl_catalog.csv"):
        self.df = pd.read_csv(csv_path)

    def search(self, query, top_k=10):
        query = query.lower()

        scores = []

        for _, row in self.df.iterrows():
            text = f"{row['name']} {row['description']} {row['skills']}".lower()

            score = 0

            for word in query.split():
                if word in text:
                    score += 1

            scores.append(score)

        self.df["score"] = scores

        results = self.df.sort_values(by="score", ascending=False)

        recommendations = []

        for _, row in results.head(top_k).iterrows():
            if row["score"] > 0:
                recommendations.append({
                    "name": row["name"],
                    "url": row["url"],
                    "test_type": row["test_type"],
                    "description": row["description"]
                })

        return recommendations