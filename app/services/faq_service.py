"""
FAQ management service.
"""
import io
from typing import List
from fastapi import UploadFile
import pandas as pd
from app.db.csv_handler import CSVHandler
from app.db.vector_store import db, reload_vector_db
from app.models.faq import FAQItem


class FAQService:
    """Service for FAQ operations."""
    
    @staticmethod
    def add_faq(faq: FAQItem) -> dict:
        """
        Add a new FAQ.
        
        Args:
            faq: FAQ item to add
            
        Returns:
            Success message or error
            
        Raises:
            ValueError: If FAQ already exists
        """
        if not CSVHandler.add_faq(faq.question, faq.answer):
            raise ValueError("FAQ already exists")
        
        # Reload vector database
        reload_vector_db()
        return {"message": "FAQ added successfully."}
    
    @staticmethod
    async def upload_faqs_csv(file: UploadFile) -> dict:
        """
        Upload FAQs from CSV file.
        
        Args:
            file: Uploaded CSV file
            
        Returns:
            Success/error message
        """
        if not file.filename.endswith(".csv"):
            return {
                "status": "error",
                "message": "Invalid file type",
                "error": "Only CSV files are supported."
            }
        
        try:
            contents = await file.read()
            df = pd.read_csv(io.BytesIO(contents))
            
            if "question" not in df.columns or "answer" not in df.columns:
                return {
                    "status": "error",
                    "message": "Invalid CSV structure",
                    "error": "CSV must contain 'question' and 'answer' columns."
                }
            
            for _, row in df.iterrows():
                question = str(row["question"]).strip()
                answer = str(row["answer"]).strip()
                if question and answer:
                    CSVHandler.add_faq(question, answer)
            
            # Reload vector database
            reload_vector_db()
            
            return {
                "status": "success",
                "message": "FAQs uploaded and added successfully."
            }
        
        except Exception as e:
            return {
                "status": "error",
                "message": "Failed to process CSV",
                "error": str(e)
            }
    
    @staticmethod
    def delete_faq(faq: FAQItem) -> dict:
        """
        Delete an FAQ.
        
        Args:
            faq: FAQ item to delete
            
        Returns:
            Success message
            
        Raises:
            ValueError: If FAQ not found
        """
        if not CSVHandler.delete_faq(faq.question, faq.answer):
            raise ValueError("FAQ not found")
        
        # Reload vector database
        reload_vector_db()
        return {"message": "FAQ deleted successfully."}
    
    @staticmethod
    def delete_faq_by_id(faq_id: str) -> dict:
        """
        Delete FAQ by ID.
        
        Args:
            faq_id: FAQ ID to delete
            
        Returns:
            Success message
            
        Raises:
            ValueError: If FAQ not found or CSV has no ID column
        """
        if not CSVHandler.delete_faq_by_id(faq_id):
            raise ValueError("FAQ with given ID not found or CSV does not contain 'id' column")
        
        # Reload vector database
        reload_vector_db()
        return {"message": f"FAQ with ID {faq_id} deleted successfully."}
    
    @staticmethod
    def delete_all_faqs() -> dict:
        """
        Delete all FAQs.
        
        Returns:
            Success message
        """
        CSVHandler.delete_all_faqs()
        
        # Reload vector database
        reload_vector_db()
        return {"message": "All FAQs deleted successfully."}
    
    @staticmethod
    def get_all_faqs() -> List[dict]:
        """
        Get all FAQs.
        
        Returns:
            List of all FAQs
        """
        return CSVHandler.get_all_faqs()
    
    @staticmethod
    def retrain_db() -> dict:
        """
        Retrain the vector database.
        
        Returns:
            Success message
        """
        reload_vector_db()
        return {"message": "Chatbot retrained successfully."}
    
    @staticmethod
    def search_faqs(query: str, k: int = 3) -> str:
        """
        Search FAQs for relevant context.
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            Combined context string from top results
        """
        try:
            docs = db.similarity_search(query, k=k)
            return "\n".join([doc.page_content for doc in docs])
        except Exception as e:
            print(f"FAQ search failed: {e}")
            return "No specific FAQ context available."
