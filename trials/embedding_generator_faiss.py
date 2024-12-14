import pickle
import faiss
from sentence_transformers import SentenceTransformer
import nltk
nltk.download('punkt')

def preprocess_text(raw_text):
    """
    Preprocess the raw text to clean and split it into chunks.
    """
    cleaned_text = raw_text.strip()
    sentences = nltk.tokenize.sent_tokenize(cleaned_text)
    chunks = []
    current_chunk = []

    for sentence in sentences:
        if len(" ".join(current_chunk + [sentence])) <= 400:
            current_chunk.append(sentence)
        else:
            chunks.append(" ".join(current_chunk))
            current_chunk = [sentence]

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    print(f"Total Chunks Created: {len(chunks)}")
    return chunks

def generate_embeddings_with_faiss(source_file, index_file, meta_file, batch_size=5):
    """
    Generate embeddings for the source text in batches, create a FAISS index, and save metadata.
    """
    model = SentenceTransformer('all-MiniLM-L6-v2')
    
    with open(source_file, 'r') as f:
        source_text = f.read()

    print("Preprocessing source text...")
    chunks = preprocess_text(source_text)
    print(f"First 2 Chunks:\n{chunks[:2]}")

    dimension = model.get_sentence_embedding_dimension()
    faiss_index = faiss.IndexFlatL2(dimension)

    print("Generating embeddings in batches...")
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i:i + batch_size]
        embeddings = model.encode(batch, convert_to_tensor=False)
        faiss_index.add(embeddings)
        print(f"Processed batch {i // batch_size + 1}/{(len(chunks) + batch_size - 1) // batch_size}")

    print(f"Total embeddings in FAISS index: {faiss_index.ntotal}")
    faiss.write_index(faiss_index, index_file)
    with open(meta_file, 'wb') as f:
        pickle.dump((chunks, source_text), f)
    
    print(f"FAISS index saved to {index_file}")
    print(f"Metadata saved to {meta_file}")

if __name__ == "__main__":
    generate_embeddings_with_faiss('source.txt', 'faiss_index.bin', 'meta.pkl', batch_size=5)
