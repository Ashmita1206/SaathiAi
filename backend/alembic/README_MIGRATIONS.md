# Database Migrations Guide

This directory contains Alembic database migrations for the AI Community Access Assistant.

## Setup

1. Ensure PostgreSQL is running (via Docker or locally):
   ```bash
   docker-compose up -d postgres
   ```

2. Set the DATABASE_URL environment variable in `.env` file:
   ```
   DATABASE_URL=postgresql://postgres:postgres@localhost:5432/community_ai
   ```

## Running Migrations

### Apply all migrations (create tables and seed data):
```bash
cd backend
python -m alembic upgrade head
```

### Check current migration version:
```bash
python -m alembic current
```

### View migration history:
```bash
python -m alembic history
```

### Rollback to previous version:
```bash
python -m alembic downgrade -1
```

### Rollback all migrations:
```bash
python -m alembic downgrade base
```

## Migration Files

- **001_initial_migration.py**: Creates all database tables (schemes, educational_resources, job_listings, user_sessions) with indexes
- **002_seed_data.py**: Populates tables with sample data:
  - 10 government schemes (PM-KISAN, Ayushman Bharat, Ujjwala, etc.)
  - 10 educational resources (SWAYAM, DIKSHA, scholarships, etc.)
  - 10 job listings (MGNREGA, delivery driver, security guard, etc.)

## Creating New Migrations

### Auto-generate migration from model changes:
```bash
python -m alembic revision --autogenerate -m "Description of changes"
```

### Create empty migration:
```bash
python -m alembic revision -m "Description of changes"
```

## Seed Data Details

### Government Schemes (10)
1. PM-KISAN - Direct income support for farmers
2. Ayushman Bharat - Health insurance for poor families
3. Ujjwala Yojana - Free gas connection
4. Sukanya Samriddhi - Girl child savings
5. MGNREGA - Rural employment guarantee
6. PM Awas Yojana - Housing for all
7. Kisan Credit Card - Farm loans
8. National Pension Scheme - Old age security
9. Beti Bachao Beti Padhao - Save girl child
10. Swachh Bharat Mission - Toilet construction

### Educational Resources (10)
1. SWAYAM - Free online courses
2. DIKSHA - School education platform
3. National Scholarship Portal
4. Skill India - Vocational training
5. e-Pathshala - Digital textbooks
6. NIOS - Open schooling
7. IGNOU - Distance learning
8. PM Scholarship for Students
9. Khan Academy - Free learning
10. Udemy - Skill courses

### Job Listings (10)
1. MGNREGA Worker - Rural manual work
2. Anganwadi Worker - Child and mother care
3. Delivery Driver - Package delivery
4. Security Guard - Building security
5. Tailor/Seamstress - Clothing work
6. Farm Helper - Agricultural work
7. House Cleaning Staff - Cleaning services
8. Street Vendor - Self-employed selling
9. Auto Rickshaw Driver - Transportation
10. Construction Worker - Building sites

## Notes

- All content is bilingual (English and Hindi)
- Seed data uses simple language suitable for low-literacy users
- Data follows the design specifications in the requirements document
- UUIDs are auto-generated for all records
