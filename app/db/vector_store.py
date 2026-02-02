"""
TF-IDF Vector Store for FAQ similarity search.
"""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from app.core.config import settings


class SimpleFAQDB:
    """TF-IDF based FAQ vector database."""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
        self.faq_data = None
        self.faq_vectors = None
        self.load_faqs()
    
    def load_faqs(self):
        """Load FAQs from CSV and create TF-IDF vectors."""
        try:
            df = pd.read_csv(settings.FAQ_CSV_PATH, encoding="utf-8")
            if df.empty:
                print("Warning: FAQ CSV is empty")
                return
                
            self.faq_data = df
            # Combine prompt and response for better semantic search
            combined_text = df['prompt'] + ' ' + df['response']
            self.faq_vectors = self.vectorizer.fit_transform(combined_text)
            print(f"Loaded {len(df)} FAQs into database")
        except Exception as e:
            print(f"Error loading FAQs: {e}")
            self.faq_data = pd.DataFrame(columns=['prompt', 'response', 'id'])
            self.faq_vectors = None
    
    def similarity_search(self, query: str, k: int = 3):
        """
        Search for similar FAQs.
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            List of document-like objects with page_content and metadata
        """
        if self.faq_vectors is None or self.faq_data is None or self.faq_data.empty:
            return []
        
        try:
            query_vector = self.vectorizer.transform([query])
            similarities = cosine_similarity(query_vector, self.faq_vectors).flatten()
            
            # Get top k results
            top_indices = similarities.argsort()[-k:][::-1]
            
            results = []
            for idx in top_indices:
                if similarities[idx] > settings.SIMILARITY_THRESHOLD:
                    faq_row = self.faq_data.iloc[idx]
                    # Create document-like object
                    doc = type('Document', (), {
                        'page_content': f"Q: {faq_row['prompt']}\nA: {faq_row['response']}",
                        'metadata': {'similarity': similarities[idx]}
                    })()
                    results.append(doc)
            
            return results
        except Exception as e:
            print(f"Error in similarity search: {e}")
            return []


# Global database instance
db = SimpleFAQDB()


def reload_vector_db():
    """Reload the FAQ database."""
    global db
    db = SimpleFAQDB()
    return db
