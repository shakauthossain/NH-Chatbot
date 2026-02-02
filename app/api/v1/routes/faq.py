"""
FAQ management API routes.
"""
from fastapi import APIRouter, UploadFile, File, HTTPException, Body, Path
from app.models.faq import FAQItem
from app.services.faq_service import FAQService


router = APIRouter()


@router.post("/add_faq")
async def add_faq(faq: FAQItem):
    """Add a new FAQ."""
    try:
        return FAQService.add_faq(faq)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/upload_faqs_csv")
async def upload_faqs_csv(file: UploadFile = File(...)):
    """Upload FAQs from CSV file."""
    return await FAQService.upload_faqs_csv(file)


@router.delete("/delete_faq")
async def delete_faq(faq: FAQItem = Body(...)):
    """Delete FAQ by question and answer."""
    try:
        return FAQService.delete_faq(faq)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/deleted/{faq_id}")
async def delete_faq_by_id(faq_id: str = Path(...)):
    """Delete FAQ by ID."""
    try:
        return FAQService.delete_faq_by_id(faq_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/delete/deleteall")
async def delete_all_faqs():
    """Delete all FAQs."""
    try:
        return FAQService.delete_all_faqs()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/get_faqs")
async def get_faqs():
    """Get all FAQs."""
    try:
        return FAQService.get_all_faqs()
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="FAQ CSV file not found.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Unexpected Error: {str(e)}")


@router.post("/retrain")
async def retrain_db():
    """Retrain the FAQ vector database."""
    try:
        return FAQService.retrain_db()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
