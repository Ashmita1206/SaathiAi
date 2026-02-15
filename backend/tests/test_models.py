"""Tests for database models."""

from datetime import datetime
from uuid import uuid4

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.models import (
    Base,
    EducationalResource,
    GovernmentScheme,
    JobListing,
    UserSession,
)


@pytest.fixture
def db_session():
    """Create an in-memory SQLite database for testing."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()


def test_government_scheme_creation(db_session):
    """Test creating a government scheme."""
    scheme = GovernmentScheme(
        name_en="PM Kisan Scheme",
        name_hi="पीएम किसान योजना",
        description_en="Financial support for farmers",
        description_hi="किसानों के लिए वित्तीय सहायता",
        eligibility_criteria_en=["Must be a farmer", "Must own land"],
        eligibility_criteria_hi=["किसान होना चाहिए", "जमीन का मालिक होना चाहिए"],
        benefits_en=["6000 rupees per year"],
        benefits_hi=["प्रति वर्ष 6000 रुपये"],
        application_process_en=["Visit website", "Fill form", "Submit documents"],
        application_process_hi=["वेबसाइट पर जाएं", "फॉर्म भरें", "दस्तावेज जमा करें"],
        category="agriculture",
        state=None,
        official_url="https://pmkisan.gov.in",
    )
    
    db_session.add(scheme)
    db_session.commit()
    
    assert scheme.id is not None
    assert scheme.name_en == "PM Kisan Scheme"
    assert scheme.category == "agriculture"
    assert scheme.created_at is not None
    assert scheme.last_updated is not None


def test_educational_resource_creation(db_session):
    """Test creating an educational resource."""
    resource = EducationalResource(
        title_en="Free Online Course",
        title_hi="मुफ्त ऑनलाइन कोर्स",
        description_en="Learn programming basics",
        description_hi="प्रोग्रामिंग की बुनियादी बातें सीखें",
        resource_type="course",
        level="beginner",
        cost="free",
        url="https://example.com/course",
        provider="Example University",
    )
    
    db_session.add(resource)
    db_session.commit()
    
    assert resource.id is not None
    assert resource.title_en == "Free Online Course"
    assert resource.resource_type == "course"
    assert resource.cost == "free"


def test_job_listing_creation(db_session):
    """Test creating a job listing."""
    job = JobListing(
        title_en="Farm Worker",
        title_hi="खेत मजदूर",
        description_en="Work on organic farm",
        description_hi="जैविक खेत पर काम करें",
        location="Punjab",
        job_type="full-time",
        skills_required=["Farming experience", "Physical fitness"],
        education_required="10th pass",
        contact_info="Contact: 9876543210",
        posted_date=datetime.now(),
    )
    
    db_session.add(job)
    db_session.commit()
    
    assert job.id is not None
    assert job.title_en == "Farm Worker"
    assert job.location == "Punjab"
    assert job.job_type == "full-time"


def test_user_session_creation(db_session):
    """Test creating a user session."""
    session = UserSession(
        language="hi",
        queries=["मुझे योजना बताएं", "शिक्षा के बारे में"],
    )
    
    db_session.add(session)
    db_session.commit()
    
    assert session.session_id is not None
    assert session.language == "hi"
    assert len(session.queries) == 2
    assert session.started_at is not None
    assert session.last_activity is not None


def test_scheme_bilingual_fields(db_session):
    """Test that all bilingual fields are present."""
    scheme = GovernmentScheme(
        name_en="Test Scheme",
        name_hi="परीक्षण योजना",
        description_en="Test description",
        description_hi="परीक्षण विवरण",
        eligibility_criteria_en=["Criteria 1"],
        eligibility_criteria_hi=["मानदंड 1"],
        benefits_en=["Benefit 1"],
        benefits_hi=["लाभ 1"],
        application_process_en=["Step 1"],
        application_process_hi=["चरण 1"],
        category="test",
    )
    
    db_session.add(scheme)
    db_session.commit()
    
    # Verify all bilingual fields exist
    assert hasattr(scheme, "name_en")
    assert hasattr(scheme, "name_hi")
    assert hasattr(scheme, "description_en")
    assert hasattr(scheme, "description_hi")
    assert hasattr(scheme, "eligibility_criteria_en")
    assert hasattr(scheme, "eligibility_criteria_hi")
    assert hasattr(scheme, "benefits_en")
    assert hasattr(scheme, "benefits_hi")
    assert hasattr(scheme, "application_process_en")
    assert hasattr(scheme, "application_process_hi")


def test_indexes_exist():
    """Test that required indexes are defined."""
    # Check GovernmentScheme indexes
    scheme_indexes = {idx.name for idx in GovernmentScheme.__table__.indexes}
    assert "idx_schemes_category" in scheme_indexes
    assert "idx_schemes_state" in scheme_indexes
    assert "idx_schemes_updated" in scheme_indexes
    
    # Check EducationalResource indexes
    resource_indexes = {idx.name for idx in EducationalResource.__table__.indexes}
    assert "idx_resources_type" in resource_indexes
    assert "idx_resources_level" in resource_indexes
    
    # Check JobListing indexes
    job_indexes = {idx.name for idx in JobListing.__table__.indexes}
    assert "idx_jobs_location" in job_indexes
    assert "idx_jobs_type" in job_indexes
    assert "idx_jobs_posted" in job_indexes
    
    # Check UserSession indexes
    session_indexes = {idx.name for idx in UserSession.__table__.indexes}
    assert "idx_sessions_user" in session_indexes
    assert "idx_sessions_started" in session_indexes
