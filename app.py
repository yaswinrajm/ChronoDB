from database import ChronoDB
from embedder import get_embedding


def main():
    # 1. Initialize ChronoDB
    db = ChronoDB()

    print("=== CHRONODB INTERACTIVE SHELL ===")

    while True:
        print("\nOptions: 1) Insert Text  2) Semantic Search  3) Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            text_id = input("Enter a unique ID (e.g., doc1): ").strip()
            text_content = input("Enter the text to store: ").strip()

            # A. Get the vector embedding using your function
            vector = get_embedding(text_content)

            # B. Insert into the database, passing text_content in the metadata dictionary
            db.insert(text_id, vector, metadata={"text": text_content})

            # C. Save the database to disk
            db.save()
            print(f"Successfully stored and indexed '{text_id}'!")

        elif choice == "2":
            query_text = input("Enter your search query: ").strip()

            # A. Get the embedding vector for the search query
            query_vector = get_embedding(query_text)

            # B. Query ChronoDB for the top 2 matches
            matches = db.query(query_vector, k=2)

            print("\n--- Top Semantic Matches ---")
            # C. Loop through your matches and print them out cleanly
            for v_id, score, meta in matches:
                print(f"[{v_id}] Score: {score:.4f} -> {meta['text']}")

        elif choice == "3":
            print("Shutting down ChronoDB.")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()