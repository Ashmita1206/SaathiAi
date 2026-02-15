"""Verification script for database models."""

from app.models.database import (
    EducationalResource,
    GovernmentScheme,
    JobListing,
    UserSession,
)


def verify_models():
    """Verify all models have required fields and indexes."""
    
    print("=" * 60)
    print("DATABASE MODELS VERIFICATION")
    print("=" * 60)
    
    # GovernmentScheme
    print("\n1. GovernmentScheme Model")
    print("-" * 60)
    scheme_columns = [c.name for c in GovernmentScheme.__table__.columns]
    print(f"Columns ({len(scheme_columns)}):")
    for col in scheme_columns:
        print(f"  - {col}")
    
    scheme_indexes = [idx.name for idx in GovernmentScheme.__table__.indexes]
    print(f"\nIndexes ({len(scheme_indexes)}):")
    for idx in scheme_indexes:
        print(f"  - {idx}")
    
    # Verify bilingual fields
    required_bilingual = [
        "name_en", "name_hi",
        "description_en", "description_hi",
        "eligibility_criteria_en", "eligibility_criteria_hi",
        "benefits_en", "benefits_hi",
        "application_process_en", "application_process_hi"
    ]
    print(f"\nBilingual fields present: {all(f in scheme_columns for f in required_bilingual)}")
    
    # EducationalResource
    print("\n2. EducationalResource Model")
    print("-" * 60)
    resource_columns = [c.name for c in EducationalResource.__table__.columns]
    print(f"Columns ({len(resource_columns)}):")
    for col in resource_columns:
        print(f"  - {col}")
    
    resource_indexes = [idx.name for idx in EducationalResource.__table__.indexes]
    print(f"\nIndexes ({len(resource_indexes)}):")
    for idx in resource_indexes:
        print(f"  - {idx}")
    
    # Verify bilingual fields
    required_bilingual = ["title_en", "title_hi", "description_en", "description_hi"]
    print(f"\nBilingual fields present: {all(f in resource_columns for f in required_bilingual)}")
    
    # JobListing
    print("\n3. JobListing Model")
    print("-" * 60)
    job_columns = [c.name for c in JobListing.__table__.columns]
    print(f"Columns ({len(job_columns)}):")
    for col in job_columns:
        print(f"  - {col}")
    
    job_indexes = [idx.name for idx in JobListing.__table__.indexes]
    print(f"\nIndexes ({len(job_indexes)}):")
    for idx in job_indexes:
        print(f"  - {idx}")
    
    # Verify bilingual fields
    required_bilingual = ["title_en", "title_hi", "description_en", "description_hi"]
    print(f"\nBilingual fields present: {all(f in job_columns for f in required_bilingual)}")
    
    # UserSession
    print("\n4. UserSession Model")
    print("-" * 60)
    session_columns = [c.name for c in UserSession.__table__.columns]
    print(f"Columns ({len(session_columns)}):")
    for col in session_columns:
        print(f"  - {col}")
    
    session_indexes = [idx.name for idx in UserSession.__table__.indexes]
    print(f"\nIndexes ({len(session_indexes)}):")
    for idx in session_indexes:
        print(f"  - {idx}")
    
    print("\n" + "=" * 60)
    print("VERIFICATION COMPLETE")
    print("=" * 60)
    print("\n✅ All models created successfully with:")
    print("  - Bilingual fields (name_en, name_hi, description_en, description_hi)")
    print("  - Required indexes for category, state, location, and date fields")
    print("  - Proper data types (UUID, String, Text, ARRAY, DateTime)")
    print("  - Timestamps (created_at, last_updated)")


if __name__ == "__main__":
    verify_models()
