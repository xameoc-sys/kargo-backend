"""Pydantic schemas for Kargo API."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class LeadCreate(BaseModel):
    """Schema for creating a new lead from demo request form."""
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    company: Optional[str] = Field(None, max_length=100)
    employees: Optional[str] = Field(None, max_length=20)


class LeadResponse(BaseModel):
    """Schema for lead response."""
    id: int
    name: str
    email: str
    company: Optional[str]
    employees: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class ContactCreate(BaseModel):
    """Schema for contact form message."""
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    message: str = Field(..., min_length=1, max_length=2000)


class ContactResponse(BaseModel):
    """Schema for contact response."""
    id: int
    name: str
    email: str
    message: str
    created_at: datetime

    class Config:
        from_attributes = True


class HealthResponse(BaseModel):
    """Schema for health check response."""
    status: str
    version: str
    timestamp: datetime


class StatsResponse(BaseModel):
    """Schema for dashboard statistics."""
    total_leads: int
    total_contacts: int
