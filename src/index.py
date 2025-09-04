import faiss, numpy as np, pickle, pathlib
from .embed import embed

def build_index(docs: dict, index_path: str):
    ids, texts = zip(*docs.items())
    vecs = embed(list(texts)).astype("float32")
    dim = vecs.shape[1]
    index = faiss.IndexFlatIP(dim)     # inner-product = cosine if vecs are L2-normed
    faiss.normalize_L2(vecs)
    index.add(vecs)
    faiss.write_index(index, index_path)
    pathlib.Path(index_path+".ids").write_bytes(pickle.dumps(ids))

def load_index(index_path: str):
    index = faiss.read_index(index_path)
    ids = pickle.loads(pathlib.Path(index_path+".ids").read_bytes())
    return index, list(ids)

def query(index, ids, vector, k=5):
    faiss.normalize_L2(vector)
    D, I = index.search(vector, k)
    return [(ids[i], float(D[0][rank])) for rank, i in enumerate(I[0])]
