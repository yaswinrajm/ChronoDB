import json
import os
from distance import cosine_similarity

class ChronoDB:
    def __init__(self,storage_path = 'database.cdb'):
        self.storage_path = storage_path
        #empty dictionary to hold data in memory
        self.vector = {}
        self.load()

    def insert(self, vector_id, vector, metadata = None):
        #taking an imcoming vector
        self.vector[vector_id] = {
            'vector': vector,
            'metadata': metadata if metadata is not None else {}

        }
        pass
    def save(self):
    # Open self.storage_path in write ('w') mode
        with open(self.storage_path, 'w') as file:
        # 2. Use json.dump() to save self.vector into the file
            json.dump(self.vector, file)
        pass

    def load(self):
        if os.path.exists(self.storage_path):
            with open(self.storage_path, 'r') as file:
                self.vector = json.load(file)
            print('database loaded successfully')
        else:
            self.vector = {}
            print('no database found. staring with a empty database')
        pass


    def query(self, query_vector, k=3):
        results = []
        for vector_id, data in self.vector.items():
            stored_vector = data["vector"]
            score = cosine_similarity(query_vector, stored_vector)
            results.append((vector_id, score, data["metadata"]))
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:k]
    pass


if __name__ == "__main__":
    db = ChronoDB()

    # Let's seed the database with three distinct concept vectors
    db.insert("apple_fruit", [1.0, 0.0, 0.0], metadata={"text": "A juicy red apple"})
    db.insert("space_rocket", [0.0, 1.0, 0.0], metadata={"text": "Falcon 9 heavy rocket launcher"})
    db.insert("banana_fruit", [0.9, 0.1, 0.0], metadata={"text": "A yellow organic banana"})
    db.save()

    # Now, let's pretend a user searches for something close to fruit
    # Our query vector points heavily toward the 'X' axis (where fruits live)
    query_vec = [1.0, 0.0, 0.0]

    # Execute search
    top_matches = db.query(query_vec, k=2)

    print("\n--- SEARCH RESULTS ---")
    for v_id, score, meta in top_matches:
        print(f"Match: {v_id} | Score: {score:.4f} | Text: {meta['text']}")