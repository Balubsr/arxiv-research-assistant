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