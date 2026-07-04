import json
import os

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

    def load(self):
        if os.path.exists(self.storage_path):
            with open(self.storage_path, 'r') as file:
                self.vector = json.load(file)
            print('database loaded successfully')
        else:
            self.vector = {}
            print('no database found. staring with a empty database')


if __name__ == "__main__":
    # 1. Initialize your DB
    db = ChronoDB()

    # 2. Try inserting a fake vector
    db.insert("doc_1", [0.1, 0.2, 0.3], metadata={"text": "Hello world"})

    # 3. Save it to disk
    db.save()
    print("Database saved successfully!")

    # 4. Check your folder! A file called 'database.cdb' should have appeared.
