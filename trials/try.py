from sentence_transformers import SentenceTransformer, util

def find_closest_match(source_text, excerpt):
    # Load pre-trained SentenceTransformer model
    model = SentenceTransformer('all-MiniLM-L6-v2')  # Lightweight, efficient for large texts
    
    # Split source text into sentences
    sentences = source_text.split('. ')
    
    # Generate embeddings for each sentence in the source text
    sentence_embeddings = model.encode(sentences, convert_to_tensor=True)
    
    # Generate embedding for the excerpt
    excerpt_embedding = model.encode(excerpt, convert_to_tensor=True)
    
    # Compute cosine similarity between the excerpt and each sentence
    similarities = util.pytorch_cos_sim(excerpt_embedding, sentence_embeddings).squeeze()
    
    # Find the sentence with the highest similarity
    best_match_index = similarities.argmax().item()
    best_match_sentence = sentences[best_match_index]
    
    # Find start and end indices in the source text
    start_idx = source_text.find(best_match_sentence)
    end_idx = start_idx + len(best_match_sentence)
    
    return start_idx, end_idx, best_match_sentence

# Example usage
if __name__ == "__main__":
    source_text = ("Breaking Bad is an American crime drama television series created and produced "
                   "by Vince Gilligan for AMC. The show aired from 2008 to 2013 and became a cultural phenomenon.")
    excerpt = "breaking bad created by vince gilligan. it is american season"
    
    start, end, match = find_closest_match(source_text, excerpt)
    print(f"Match found:\nStart Index: {start}\nEnd Index: {end}\nMatched Sentence: {match}")

