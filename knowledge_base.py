import chromadb
import schedule
import time
import threading
from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict, Any
import json
import hashlib
import numpy as np

class DynamicKnowledgeBase:
    def __init__(self, db_path="./chroma_db"):
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection("knowledge_base")
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.documents = []
        self.sources = {}
        self.update_history = []
        self.is_running = False
        
    def add_source(self, source_id: str, source_config: Dict[str, Any]):
        """Add a new data source for monitoring"""
        self.sources[source_id] = {
            **source_config,
            'last_updated': None,
            'status': 'inactive'
        }
        
    def process_documents(self, documents: List[Dict[str, str]], source_id: str):
        """Process and add documents to vector database"""
        for doc in documents:
            content = doc.get('content', '')
            if not content.strip():
                continue
                
            metadata = {
                'source': source_id,
                'title': doc.get('title', ''),
                'timestamp': datetime.now().isoformat(),
                'hash': hashlib.md5(content.encode()).hexdigest()
            }
            
            # Check if document already exists
            existing = self.collection.get(where={"hash": metadata['hash']})
            if not existing['ids']:
                doc_id = f"{source_id}_{len(self.collection.get()['ids'])}"
                
                # Store in ChromaDB (using dummy embedding)
                self.collection.add(
                    embeddings=[[0.0] * 100],  # Dummy embedding
                    documents=[content],
                    metadatas=[metadata],
                    ids=[doc_id]
                )
                
                # Store for local similarity search
                self.documents.append({
                    'id': doc_id,
                    'content': content,
                    'metadata': metadata
                })
                
                self.update_history.append({
                    'timestamp': datetime.now().isoformat(),
                    'source': source_id,
                    'action': 'added',
                    'document_id': doc_id
                })
    
    def query(self, query_text: str, n_results: int = 3) -> List[Dict]:
        """Query the knowledge base using TF-IDF similarity"""
        if not self.documents:
            return []
            
        # Get all document contents
        doc_contents = [doc['content'] for doc in self.documents]
        
        # Add query to the corpus for vectorization
        all_texts = doc_contents + [query_text]
        
        try:
            # Vectorize all texts
            tfidf_matrix = self.vectorizer.fit_transform(all_texts)
            
            # Calculate similarity between query and documents
            query_vector = tfidf_matrix[-1]  # Last item is the query
            doc_vectors = tfidf_matrix[:-1]   # All except the query
            
            similarities = cosine_similarity(query_vector, doc_vectors).flatten()
            
            # Get top results
            top_indices = similarities.argsort()[-n_results:][::-1]
            
            results = []
            for idx in top_indices:
                if similarities[idx] > 0.01:  # Lower threshold for better results
                    results.append({
                        'content': self.documents[idx]['content'],
                        'metadata': self.documents[idx]['metadata'],
                        'distance': 1 - similarities[idx]  # Convert similarity to distance
                    })
            
            return results
            
        except Exception as e:
            print(f"Query error: {e}")
            return []
    
    def get_stats(self) -> Dict[str, Any]:
        """Get knowledge base statistics"""
        total_docs = len(self.documents)
        
        source_counts = {}
        for doc in self.documents:
            source = doc['metadata'].get('source', 'unknown')
            source_counts[source] = source_counts.get(source, 0) + 1
            
        return {
            'total_documents': total_docs,
            'sources': len(self.sources),
            'source_distribution': source_counts,
            'last_update': max([h['timestamp'] for h in self.update_history]) if self.update_history else None
        }
    
    def start_monitoring(self):
        """Start the monitoring system"""
        self.is_running = True
        
        def run_scheduler():
            while self.is_running:
                schedule.run_pending()
                time.sleep(1)
                
        threading.Thread(target=run_scheduler, daemon=True).start()
    
    def stop_monitoring(self):
        """Stop the monitoring system"""
        self.is_running = False
        schedule.clear()