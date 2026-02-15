"""Pydantic schemas for API request/response validation."""

from datetime import datetime
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel, Field


class GovernmentSchemeBase(BaseModel):
    """Base government scheme schema."""
    
    name_en: str = Field(..., max_length=255)
    name_hi: str = Field(..., max_length=255)
    description_en: str
    description_hi: str
    eligibility_criteria_en: List[str]
    eligibility_criteria_hi: List[str]
    benefits_en: List[str]
    benefits_hi: List[str]
    application_process_en: List[str]
    application_process_hi: List[str]
    category: str = Field(..., max_length=50)
    state: Optional[str] = Field(None, max_length=50)
    official_url: Optional[str] = Field(None, max_length=500)


class GovernmentSchemeCreate(GovernmentSchemeBase):
    """Schema for creating a government scheme."""
    pass


class GovernmentSchemeResponse(GovernmentSchemeBase):
    """Schema for government scheme response."""
    
    id: UUID
    last_updated: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True


class EducationalResourceBase(BaseModel):
    """Base educational resource schema."""
    
    title_en: str = Field(..., max_length=255)
    title_hi: str = Field(..., max_length=255)
    description_en: str
    description_hi: str
    resource_type: str = Field(..., max_length=50)
    level: str = Field(..., max_length=50)
    cost: str = Field(..., max_length=20)
    url: str = Field(..., max_length=500)
    provider: Optional[str] = Field(None, max_length=255)


class EducationalResourceCreate(EducationalResourceBase):
    """Schema for creating an educational resource."""
    pass


class EducationalResourceResponse(EducationalResourceBase):
    """Schema for educational resource response."""
    
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


class JobListingBase(BaseModel):
    """Base job listing schema."""
    
    title_en: str = Field(..., max_length=255)
    title_hi: str = Field(..., max_length=255)
    description_en: str
    description_hi: str
    location: str = Field(..., max_length=255)
    job_type: str = Field(..., max_length=50)
    skills_required: List[str]
    education_required: Optional[str] = Field(None, max_length=100)
    contact_info: str


class JobListingCreate(JobListingBase):
    """Schema for creating a job listing."""
    
    posted_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None


class JobListingResponse(JobListingBase):
    """Schema for job listing response."""
    
    id: UUID
    posted_date: datetime
    expiry_date: Optional[datetime]
    created_at: datetime
    
    class Config:
        from_attributes = True


class UserSessionBase(BaseModel):
    """Base user session schema."""
    
    language: str = Field(..., max_length=10)
    queries: List[str] = Field(default_factory=list)


class UserSessionCreate(UserSessionBase):
    """Schema for creating a user session."""
    
    user_id: Optional[UUID] = None


class UserSessionResponse(UserSessionBase):
    """Schema for user session response."""
    
    session_id: UUID
    user_id: Optional[UUID]
    started_at: datetime
    last_activity: datetime
    
    class Config:
        from_attributes = True
