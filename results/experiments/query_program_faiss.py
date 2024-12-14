import pickle
import faiss
from sentence_transformers import SentenceTransformer, util

def query_with_faiss(excerpt, index_file, meta_file, top_k=3):
    # Load pre-trained model
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    # Load FAISS index and metadata
    faiss_index = faiss.read_index(index_file)
    with open(meta_file, 'rb') as f:
        chunks, source_text = pickle.load(f)
    
    # Generate embedding for the excerpt
    excerpt_embedding = model.encode(excerpt, convert_to_tensor=False).reshape(1, -1)
    
    # Retrieve top-k nearest chunks
    distances, indices = faiss_index.search(excerpt_embedding, top_k)
    matched_chunks = [chunks[i] for i in indices[0]]
    
    # Refine match within top-k chunks
    best_match = None
    best_score = float('-inf')
    start_idx, end_idx = -1, -1
    for chunk in matched_chunks:
        score = util.pytorch_cos_sim(model.encode(chunk), model.encode(excerpt))[0][0].item()
        if score > best_score:
            best_score = score
            best_match = chunk
            start_idx = source_text.find(chunk)
            end_idx = start_idx + len(chunk)
    
    return start_idx, end_idx, best_match

# Run this program to query
if __name__ == "__main__":
    excerpt = ""
    start, end, match = query_with_faiss(excerpt, 'faiss_index.bin', 'meta.pkl', top_k=3)
    print(f"Match found:\nStart Index: {start}\nEnd Index: {end}\nMatched Chunk: {match}")
