"""
Database Models for GEO Scanner
SQLAlchemy models for scan tracking and results storage
"""
import os
from datetime import datetime
from typing import Dict, Any, Optional
from sqlalchemy import Column, String, Integer, DateTime, Text, JSON, Boolean
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Load environment variables
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env'))

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./geo_scanner.db")

# Create async engine
engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

Base = declarative_base()

class Scan(Base):
    """Scan tracking model"""
    __tablename__ = "scans"
    
    id = Column(String, primary_key=True, index=True)
    website_url = Column(String, nullable=False, index=True)  # Index for lookups
    company_name = Column(String, nullable=False, index=True)  # Index for search
    contact_email = Column(String, nullable=False, index=True)  # Index for rate limiting
    contact_name = Column(String, nullable=False)
    industry = Column(String, nullable=True)
    
    # Status tracking
    status = Column(String, default="initiated", index=True)  # Index for status queries
    progress = Column(Integer, default=0)  # 0-100
    current_step = Column(String, default="initializing")
    message = Column(Text, nullable=True)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
    
    # Error tracking
    error = Column(Text, nullable=True)
    retry_count = Column(Integer, default=0)

class ScanResult(Base):
    """Scan results storage model"""
    __tablename__ = "scan_results"
    
    id = Column(String, primary_key=True, index=True)
    results = Column(JSON, default={})  # Store all scan data as JSON
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class EmailLog(Base):
    """Email delivery tracking"""
    __tablename__ = "email_logs"
    
    id = Column(String, primary_key=True, index=True)
    scan_id = Column(String, nullable=False, index=True)
    recipient_email = Column(String, nullable=False)
    email_type = Column(String, nullable=False)  # report, notification, etc.
    status = Column(String, default="pending")  # pending, sent, failed
    sent_at = Column(DateTime, nullable=True)
    error_message = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)

# Database session management
async def get_db_session():
    """Get database session with proper cleanup"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

async def init_db():
    """Initialize database tables"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Utility functions for database operations
async def create_scan_record(
    scan_id: str,
    website_url: str,
    company_name: str,
    contact_email: str,
    contact_name: str,
    industry: Optional[str] = None
) -> Scan:
    """Create a new scan record"""
    async with AsyncSessionLocal() as session:
        scan = Scan(
            id=scan_id,
            website_url=website_url,
            company_name=company_name,
            contact_email=contact_email,
            contact_name=contact_name,
            industry=industry
        )
        session.add(scan)
        await session.commit()
        await session.refresh(scan)
        return scan

async def update_scan_status(
    scan_id: str,
    status: str,
    progress: int,
    current_step: str,
    message: Optional[str] = None,
    error: Optional[str] = None
) -> bool:
    """Update scan status and progress"""
    async with AsyncSessionLocal() as session:
        try:
            scan = await session.get(Scan, scan_id)
            if not scan:
                return False
            
            scan.status = status
            scan.progress = progress
            scan.current_step = current_step
            scan.updated_at = datetime.utcnow()
            
            if message:
                scan.message = message
            if error:
                scan.error = error
            if status == "complete":
                scan.completed_at = datetime.utcnow()
            
            await session.commit()
            return True
        except Exception:
            await session.rollback()
            return False

async def save_scan_results(scan_id: str, results: Dict[str, Any]) -> bool:
    """Save scan results to database"""
    async with AsyncSessionLocal() as session:
        try:
            # Check if results exist
            from sqlalchemy import select
            result = await session.execute(select(ScanResult).where(ScanResult.id == scan_id))
            scan_result = result.scalar_one_or_none()
            
            if not scan_result:
                scan_result = ScanResult(id=scan_id, results={})
                session.add(scan_result)
            
            # Update results
            scan_result.results.update(results)
            scan_result.updated_at = datetime.utcnow()
            await session.commit()
            return True
        except Exception as e:
            await session.rollback()
            print(f"Database save error: {e}")
            return False

async def get_scan_results(scan_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve scan results"""
    async with AsyncSessionLocal() as session:
        try:
            from sqlalchemy import select
            result = await session.execute(select(ScanResult).where(ScanResult.id == scan_id))
            scan_result = result.scalar_one_or_none()
            return scan_result.results if scan_result else None
        except Exception:
            return None

async def log_email_delivery(
    scan_id: str,
    recipient_email: str,
    email_type: str,
    status: str,
    error_message: Optional[str] = None
) -> bool:
    """Log email delivery attempt"""
    async with AsyncSessionLocal() as session:
        try:
            email_log = EmailLog(
                id=f"{scan_id}_{email_type}_{datetime.utcnow().timestamp()}",
                scan_id=scan_id,
                recipient_email=recipient_email,
                email_type=email_type,
                status=status,
                sent_at=datetime.utcnow() if status == "sent" else None,
                error_message=error_message
            )
            session.add(email_log)
            await session.commit()
            return True
        except Exception:
            await session.rollback()
            return False