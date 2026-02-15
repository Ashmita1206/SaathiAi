"""Initial migration with all tables

Revision ID: 001
Revises: 
Create Date: 2024-01-15 10:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Create schemes table
    op.create_table(
        'schemes',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('name_en', sa.String(length=255), nullable=False),
        sa.Column('name_hi', sa.String(length=255), nullable=False),
        sa.Column('description_en', sa.Text(), nullable=False),
        sa.Column('description_hi', sa.Text(), nullable=False),
        sa.Column('eligibility_criteria_en', postgresql.ARRAY(sa.Text()), nullable=False),
        sa.Column('eligibility_criteria_hi', postgresql.ARRAY(sa.Text()), nullable=False),
        sa.Column('benefits_en', postgresql.ARRAY(sa.Text()), nullable=False),
        sa.Column('benefits_hi', postgresql.ARRAY(sa.Text()), nullable=False),
        sa.Column('application_process_en', postgresql.ARRAY(sa.Text()), nullable=False),
        sa.Column('application_process_hi', postgresql.ARRAY(sa.Text()), nullable=False),
        sa.Column('category', sa.String(length=50), nullable=False),
        sa.Column('state', sa.String(length=50), nullable=True),
        sa.Column('official_url', sa.String(length=500), nullable=True),
        sa.Column('last_updated', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_schemes_category', 'schemes', ['category'])
    op.create_index('idx_schemes_state', 'schemes', ['state'])
    op.create_index('idx_schemes_updated', 'schemes', ['last_updated'])

    # Create educational_resources table
    op.create_table(
        'educational_resources',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('title_en', sa.String(length=255), nullable=False),
        sa.Column('title_hi', sa.String(length=255), nullable=False),
        sa.Column('description_en', sa.Text(), nullable=False),
        sa.Column('description_hi', sa.Text(), nullable=False),
        sa.Column('resource_type', sa.String(length=50), nullable=False),
        sa.Column('level', sa.String(length=50), nullable=False),
        sa.Column('cost', sa.String(length=20), nullable=False),
        sa.Column('url', sa.String(length=500), nullable=False),
        sa.Column('provider', sa.String(length=255), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_resources_type', 'educational_resources', ['resource_type'])
    op.create_index('idx_resources_level', 'educational_resources', ['level'])

    # Create job_listings table
    op.create_table(
        'job_listings',
        sa.Column('id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('title_en', sa.String(length=255), nullable=False),
        sa.Column('title_hi', sa.String(length=255), nullable=False),
        sa.Column('description_en', sa.Text(), nullable=False),
        sa.Column('description_hi', sa.Text(), nullable=False),
        sa.Column('location', sa.String(length=255), nullable=False),
        sa.Column('job_type', sa.String(length=50), nullable=False),
        sa.Column('skills_required', postgresql.ARRAY(sa.Text()), nullable=False),
        sa.Column('education_required', sa.String(length=100), nullable=True),
        sa.Column('contact_info', sa.Text(), nullable=False),
        sa.Column('posted_date', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.Column('expiry_date', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_jobs_location', 'job_listings', ['location'])
    op.create_index('idx_jobs_type', 'job_listings', ['job_type'])
    op.create_index('idx_jobs_posted', 'job_listings', ['posted_date'])

    # Create user_sessions table
    op.create_table(
        'user_sessions',
        sa.Column('session_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column('language', sa.String(length=10), nullable=False),
        sa.Column('queries', postgresql.ARRAY(sa.Text()), nullable=False, server_default='{}'),
        sa.Column('started_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.Column('last_activity', sa.DateTime(), nullable=False, server_default=sa.text('now()')),
        sa.PrimaryKeyConstraint('session_id')
    )
    op.create_index('idx_sessions_user', 'user_sessions', ['user_id'])
    op.create_index('idx_sessions_started', 'user_sessions', ['started_at'])


def downgrade() -> None:
    # Drop tables in reverse order
    op.drop_index('idx_sessions_started', table_name='user_sessions')
    op.drop_index('idx_sessions_user', table_name='user_sessions')
    op.drop_table('user_sessions')

    op.drop_index('idx_jobs_posted', table_name='job_listings')
    op.drop_index('idx_jobs_type', table_name='job_listings')
    op.drop_index('idx_jobs_location', table_name='job_listings')
    op.drop_table('job_listings')

    op.drop_index('idx_resources_level', table_name='educational_resources')
    op.drop_index('idx_resources_type', table_name='educational_resources')
    op.drop_table('educational_resources')

    op.drop_index('idx_schemes_updated', table_name='schemes')
    op.drop_index('idx_schemes_state', table_name='schemes')
    op.drop_index('idx_schemes_category', table_name='schemes')
    op.drop_table('schemes')
