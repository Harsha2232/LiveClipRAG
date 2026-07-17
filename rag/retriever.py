import numpy as np

def retrieve_chunks(query_embedding, index, chunks, top_k=3):

    query_embedding = np.array([query_embedding]).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    return [chunks[i] for i in indices[0]]