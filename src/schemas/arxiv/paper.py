from datetime import datetime
from typing import List, Optional, Dict, Any
from uuid import UUID

from pydantic import BaseModel, Field


class ArxivPaper(BaseModel):
    """Schema for arXiv API response Data."""

    arxiv_id: str = Field(..., description="arXiv paper ID")
    title: str = Field(..., description="Paper title")
    authors: List[str] = Field(..., description="List of author names")
    abstract: str = Field(..., description="Paper abstrct")
    categories: List[str] = Field(..., description="Paper Categories")
    published_date: str = Field(..., description="Date Published on arXiv (ISO format)")
    pdf_url: str = Field(..., description="URL to PDF")





class PaperBase(BaseModel):
    arxiv_id: str = Field(..., description="arXiv paper ID")
    title: str = Field(..., description="Paper title")
    authors: List[str] = Field(..., description="List of author names")
    abstract: str = Field(..., description="Paper abstrct")
    categories: List[str] = Field(..., description="Paper Categories")
    published_date: datetime = Field(..., description="Date Published on arXiv")
    pdf_url: str = Field(..., description="URL to PDF")



class PaperCreate(PaperBase):
    raw_text: Optional[str] = Field(None, description="Full raw text extracted from pdf")
    sections: Optional[List[Dict[str, Any]]] = Field(None, description="List of sections with titles and content")
    references: Optional[List[Dict[str, Any]]] = Field(None, description="List of refrences if extracted")


    parser_used: Optional[str] = Field(None, description="which parser was used (DOCLING, etc.)")
    parser_metadata: Optional[Dict[str, Any]] = Field(None, description="Additional parser method")
    pdf_processed: Optional[bool] = Field(False, description="whether PDF was sucessfully processed")
    pdf_processing_data: Optional[datetime] = Field(None, description="when PDF was processed")