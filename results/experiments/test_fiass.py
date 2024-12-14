import faiss
import numpy as np

# Dummy data for testing
dimension = 128  # Set an arbitrary embedding size
index = faiss.IndexFlatL2(dimension)

# Generate random data
data = np.random.random((10, dimension)).astype('float32')
index.add(data)

# Perform a search
query = np.random.random((1, dimension)).astype('float32')
distances, indices = index.search(query, 3)  # Find top-3 nearest neighbors

print("Test passed!")
print("Distances:", distances)
print("Indices:", indices)

