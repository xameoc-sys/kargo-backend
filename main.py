"""
Kargo AdTech Backend API
FastAPI backend for Kargo landing page.
"""
from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from contextlib import asynccontextmanager

from database import init_db, get_db, Lead, ContactMessage
from schemas import (
    LeadCreate,
    LeadResponse,
    ContactCreate,
    ContactResponse,
    HealthResponse,
    StatsResponse,
)

VERSION = "1.0.0"


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan: init db on startup."""
    await init_db()
    yield


app = FastAPI(
    title="Kargo API",
    description="Backend API for Kargo AdTech platform",
    version=VERSION,
    lifespan=lifespan,
)

# CORS middleware - allow frontend to communicate
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =============================================================================
# Health & Info Endpoints
# =============================================================================

@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        version=VERSION,
        timestamp=datetime.utcnow(),
    )


@app.get("/api/stats", response_model=StatsResponse, tags=["Stats"])
async def get_stats(db: AsyncSession = Depends(get_db)):
    """Get aggregated statistics."""
    leads_count = await db.scalar(select(func.count(Lead.id)))
    contacts_count = await db.scalar(select(func.count(ContactMessage.id)))

    return StatsResponse(
        total_leads=leads_count or 0,
        total_contacts=contacts_count or 0,
    )


# =============================================================================
# Lead / Demo Request Endpoints
# =============================================================================

@app.post(
    "/api/leads",
    response_model=LeadResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Leads"],
)
async def create_lead(lead: LeadCreate, db: AsyncSession = Depends(get_db)):
    """
    Create a new lead from demo request form.
    This is the endpoint your landing page form should POST to.
    """
    db_lead = Lead(
        name=lead.name,
        email=lead.email,
        company=lead.company,
        employees=lead.employees,
    )
    db.add(db_lead)
    await db.commit()
    await db.refresh(db_lead)
    return db_lead


@app.get("/api/leads", response_model=list[LeadResponse], tags=["Leads"])
async def list_leads(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
):
    """List all leads (for admin dashboard)."""
    result = await db.execute(
        select(Lead).order_by(Lead.created_at.desc()).offset(skip).limit(limit)
    )
    return result.scalars().all()


@app.get("/api/leads/{lead_id}", response_model=LeadResponse, tags=["Leads"])
async def get_lead(lead_id: int, db: AsyncSession = Depends(get_db)):
    """Get a specific lead by ID."""
    result = await db.execute(select(Lead).where(Lead.id == lead_id))
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lead with id {lead_id} not found",
        )
    return lead


@app.delete("/api/leads/{lead_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Leads"])
async def delete_lead(lead_id: int, db: AsyncSession = Depends(get_db)):
    """Delete a lead."""
    result = await db.execute(select(Lead).where(Lead.id == lead_id))
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lead with id {lead_id} not found",
        )

    await db.delete(lead)
    await db.commit()


# =============================================================================
# Contact Form Endpoints
# =============================================================================

@app.post(
    "/api/contact",
    response_model=ContactResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Contact"],
)
async def create_contact(contact: ContactCreate, db: AsyncSession = Depends(get_db)):
    """
    Create a new contact message.
    """
    db_contact = ContactMessage(
        name=contact.name,
        email=contact.email,
        message=contact.message,
    )
    db.add(db_contact)
    await db.commit()
    await db.refresh(db_contact)
    return db_contact


@app.get("/api/contact", response_model=list[ContactResponse], tags=["Contact"])
async def list_contacts(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
):
    """List all contact messages."""
    result = await db.execute(
        select(ContactMessage).order_by(ContactMessage.created_at.desc()).offset(skip).limit(limit)
    )
    return result.scalars().all()


# =============================================================================
# Run locally
# =============================================================================

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
