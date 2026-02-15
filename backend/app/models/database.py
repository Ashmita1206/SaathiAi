"""SQLAlchemy database models."""

from datetime import datetime
from typing import List
from uuid import uuid4

from sqlalchemy import (
    ARRAY,
    Column,
    DateTime,
    Index,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class GovernmentScheme(Base):
    """Government scheme model with bilingual fields."""
    
    __tablename__ = "schemes"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    
    # Bilingual name fields
    name_en = Column(String(255), nullable=False)
    name_hi = Column(String(255), nullable=False)
    
    # Bilingual description fields
    description_en = Column(Text, nullable=False)
    description_hi = Column(Text, nullable=False)
    
    # Bilingual eligibility criteria
    eligibility_criteria_en = Column(ARRAY(Text), nullable=False)
    eligibility_criteria_hi = Column(ARRAY(Text), nullable=False)
    
    # Bilingual benefits
    benefits_en = Column(ARRAY(Text), nullable=False)
    benefits_hi = Column(ARRAY(Text), nullable=False)
    
    # Bilingual application process
    application_process_en = Column(ARRAY(Text), nullable=False)
    application_process_hi = Column(ARRAY(Text), nullable=False)
    
    # Metadata fields
    category = Column(String(50), nullable=False, index=True)
    state = Column(String(50), nullable=True, index=True)
    official_url = Column(String(500), nullable=True)
    
    # Timestamps
    last_updated = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now(), index=True)
    created_at = Column(DateTime, nullable=False, default=func.now())
    
    # Additional indexes
    __table_args__ = (
        Index('idx_schemes_category', 'category'),
        Index('idx_schemes_state', 'state'),
        Index('idx_schemes_updated', 'last_updated'),
    )


class EducationalResource(Base):
    """Educational resource model with bilingual fields."""
    
    __tablename__ = "educational_resources"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    
    # Bilingual title fields
    title_en = Column(String(255), nullable=False)
    title_hi = Column(String(255), nullable=False)
    
    # Bilingual description fields
    description_en = Column(Text, nullable=False)
    description_hi = Column(Text, nullable=False)
    
    # Metadata fields
    resource_type = Column(String(50), nullable=False, index=True)
    level = Column(String(50), nullable=False, index=True)
    cost = Column(String(20), nullable=False)
    url = Column(String(500), nullable=False)
    provider = Column(String(255), nullable=True)
    
    # Timestamp
    created_at = Column(DateTime, nullable=False, default=func.now())
    
    # Additional indexes
    __table_args__ = (
        Index('idx_resources_type', 'resource_type'),
        Index('idx_resources_level', 'level'),
    )


class JobListing(Base):
    """Job listing model with bilingual fields."""
    
    __tablename__ = "job_listings"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    
    # Bilingual title fields
    title_en = Column(String(255), nullable=False)
    title_hi = Column(String(255), nullable=False)
    
    # Bilingual description fields
    description_en = Column(Text, nullable=False)
    description_hi = Column(Text, nullable=False)
    
    # Metadata fields
    location = Column(String(255), nullable=False, index=True)
    job_type = Column(String(50), nullable=False, index=True)
    skills_required = Column(ARRAY(Text), nullable=False)
    education_required = Column(String(100), nullable=True)
    contact_info = Column(Text, nullable=False)
    
    # Timestamps
    posted_date = Column(DateTime, nullable=False, default=func.now(), index=True)
    expiry_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, nullable=False, default=func.now())
    
    # Additional indexes
    __table_args__ = (
        Index('idx_jobs_location', 'location'),
        Index('idx_jobs_type', 'job_type'),
        Index('idx_jobs_posted', 'posted_date'),
    )


class UserSession(Base):
    """User session model for conversation context."""
    
    __tablename__ = "user_sessions"
    
    session_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=True, index=True)
    language = Column(String(10), nullable=False)
    queries = Column(ARRAY(Text), nullable=False, default=list)
    
    # Timestamps
    started_at = Column(DateTime, nullable=False, default=func.now(), index=True)
    last_activity = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())
    
    # Additional indexes
    __table_args__ = (
        Index('idx_sessions_user', 'user_id'),
        Index('idx_sessions_started', 'started_at'),
    )
