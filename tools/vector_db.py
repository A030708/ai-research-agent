import chromadb
from sentence_transformers import SentenceTransformer
from typing import List, Dict

class VectorDB:
    def __init__(self, db_path="./chroma_db"):
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection("papers")
        self.embedder = SentenceTransformer('all-MiniLM-L6-v2')
    
    def add_papers(self, papers: List[Dict]):
        for i, paper in enumerate(papers):
            text = f"Title: {paper['title']}\n\nAbstract: {paper['summary']}"
            embedding = self.embedder.encode(text).tolist()
            
            self.collection.add(
                embeddings=[embedding],
                documents=[text],
                metadatas=[{
                    "title": paper["title"],
                    "url": paper.get("url", ""),
                    "authors": ", ".join(paper.get("authors", [])[:5]),
                    "published": paper.get("published", "")
                }],
                ids=[f"paper_{i}_{hash(paper['title'])}"]
            )
    
    def search(self, query: str, n_results: int = 5):
        query_embedding = self.embedder.encode(query).tolist()
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        return results

if __name__ == "__main__":
    from tools.arxiv_tool import search_arxiv
    
    db = VectorDB()
    papers = search_arxiv("AI healthcare", 5)
    db.add_papers(papers)
    results = db.search("machine learning diagnosis")
    print(f"Retrieved papers")