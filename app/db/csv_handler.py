"""
CSV file handler for FAQ management.
"""
import uuid
import pandas as pd
from typing import List, Dict
from app.core.config import settings


class CSVHandler:
    """Handler for FAQ CSV operations."""
    
    @staticmethod
    def read_faqs() -> pd.DataFrame:
        """Read FAQs from CSV file."""
        try:
            return pd.read_csv(settings.FAQ_CSV_PATH, encoding="utf-8")
        except FileNotFoundError:
            return pd.DataFrame(columns=["id", "prompt", "response"])
    
    @staticmethod
    def write_faqs(df: pd.DataFrame):
        """Write FAQs to CSV file."""
        df.to_csv(settings.FAQ_CSV_PATH, index=False, encoding="utf-8")
    
    @staticmethod
    def add_faq(question: str, answer: str) -> bool:
        """
        Add a new FAQ entry.
        
        Returns:
            True if added, False if already exists
        """
        df = CSVHandler.read_faqs()
        
        # Check if FAQ already exists
        if not ((df["prompt"] == question) & (df["response"] == answer)).any():
            new_row = pd.DataFrame([{
                "id": str(uuid.uuid4()), 
                "prompt": question, 
                "response": answer
            }])
            df = pd.concat([df, new_row], ignore_index=True)
            CSVHandler.write_faqs(df)
            return True
        return False
    
    @staticmethod
    def delete_faq(question: str, answer: str) -> bool:
        """
        Delete FAQ by question and answer.
        
        Returns:
            True if deleted, False if not found
        """
        df = CSVHandler.read_faqs()
        filtered_df = df[~((df["prompt"] == question) & (df["response"] == answer))]
        
        if len(df) == len(filtered_df):
            return False
        
        CSVHandler.write_faqs(filtered_df)
        return True
    
    @staticmethod
    def delete_faq_by_id(faq_id: str) -> bool:
        """
        Delete FAQ by ID.
        
        Returns:
            True if deleted, False if not found
        """
        df = CSVHandler.read_faqs()
        
        if "id" not in df.columns:
            return False
        
        filtered_df = df[df["id"] != faq_id]
        
        if len(filtered_df) == len(df):
            return False
        
        CSVHandler.write_faqs(filtered_df)
        return True
    
    @staticmethod
    def delete_all_faqs():
        """Delete all FAQs."""
        df = pd.DataFrame(columns=["id", "prompt", "response"])
        CSVHandler.write_faqs(df)
    
    @staticmethod
    def get_all_faqs() -> List[Dict]:
        """Get all FAQs as list of dictionaries."""
        df = CSVHandler.read_faqs()
        df = df.astype(str)
        return df.rename(columns={"prompt": "question", "response": "answer"}).to_dict(orient="records")
