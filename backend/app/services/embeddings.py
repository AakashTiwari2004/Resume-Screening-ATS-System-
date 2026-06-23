from sentence_transformers import SentenceTransformer
import numpy as np

class EmbeddingModel:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed_text(self, text: str):
        # returns a single vector (list) for a single text
        vec = self.model.encode(text, convert_to_numpy=True)
        return vec.tolist()

    def embed_texts(self, texts):
        arr = self.model.encode(texts, convert_to_numpy=True)
        return [v.tolist() for v in arr]
