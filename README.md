# ChronoDB ⚡

ChronoDB is a high-performance, file-persistent **Vector Storage Engine** built from scratch in Python. Unlike traditional relational databases that rely on exact string matching, ChronoDB handles unstructured data by representing text semantics as coordinates in a high-dimensional vector space, executing real-time similarity sweeps using dense mathematical matrices.

---

## 🏗️ System Architecture

ChronoDB splits its operational lifecycle into two distinct execution paths:

1. **The Write Path (Ingestion):** Raw unstructured text strings are processed through a local, open-source Transformer architecture (`all-MiniLM-L6-v2`) to compress the semantic context into a dense, 384-dimensional floating-point array (embedding). The array is indexed along with a unique document ID and a user-defined metadata dictionary, then serialized directly into an on-disk `.cdb` (ChronoDatabase) flat-file format.
2. **The Read Path (Query Optimization):** Inbound queries are instantly embedded into the matching 384-dimensional space. The engine initializes a high-speed matrix sweep utilizing **NumPy** to calculate the spatial **Cosine Similarity** across every stored entry, sorting and ranking the dataset using a K-Nearest Neighbors (KNN) routine.

---

## 🛠️ Tech Stack & Key Modules

* **Language:** Python 3
* **Vector Mathematics:** `NumPy` (Optimized matrix dot products and linear algebra norm calculations)
* **Machine Learning Model:** `sentence-transformers` (`all-MiniLM-L6-v2` running entirely on local CPU edge compute)
* **Data Persistence:** Built-in `json` serialization router mapping document memory matrices directly onto disk storage.

---

## 📦 Directory Structure

```text
ChronoDB/
│
├── app.py             # Main interactive shell interface and runtime loop
├── database.py        # ChronoDB core storage schema, serialization mechanisms, and query router
├── distance.py        # Low-level mathematical execution engine (Cosine Similarity)
├── embedder.py        # Local Transformer model pipeline integration
└── database.cdb       # Custom on-disk flat-file index storage (Generated at runtime)
