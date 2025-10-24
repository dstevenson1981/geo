"""
Main FastAPI Application - GEO Scanner Orchestrator
Coordinates all scanning components and manages the complete workflow
"""
import os
import sys
import uuid
import asyncio
import logging
from datetime import datetime
from typing import Dict, List, Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, BackgroundTasks, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, validator
import uvicorn

# Add the backend directory to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import scanner components
from scanners.technical_scanner import TechnicalScanner
from scanners.ai_description_generator import AIDescriptionGenerator
from scanners.competitor_finder import CompetitorFinder
from scanners.prompt_generator import PromptGenerator
from scanners.ai_response_collector import AIResponseCollector
from scanners.response_parser import ResponseParser
from utils.report_generator import ReportGenerator
from utils.email_sender import EmailSender

# Import database models
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import Scan, ScanResult, get_db_session

# Import error handlers and logging
from utils.error_handlers import (
    GEOScannerException,
    ScanNotFoundError,
    InvalidURLError,
    APIRateLimitError,
    EmailSendError,
    DatabaseError,
    ExternalAPIError,
    geo_scanner_exception_handler,
    http_exception_handler,
    validation_exception_handler,
    generic_exception_handler,
    retry_on_error,
    with_timeout,
)
from utils.logging_config import get_logger, get_request_id
from utils.middleware import RequestIDMiddleware, RequestLoggingMiddleware
from utils.security import SecurityHeadersMiddleware, sanitize_input, validate_url, validate_email
from utils.rate_limiter import rate_limiter
from utils.cache import ai_response_cache
from fastapi.exceptions import RequestValidationError

# Configure logging
logger = get_logger(__name__)

# Pydantic models for API
class ScanRequest(BaseModel):
    """Request model for initiating a scan"""
    website_url: str = Field(..., description="Website URL to scan")
    company_name: str = Field(..., description="Company name")
    email: str = Field(..., description="Contact email for results")
    description: str = Field(..., description="Business description")
    competitors: List[str] = Field(..., description="List of competitor names")

class ScanStatus(BaseModel):
    """Response model for scan status"""
    scan_id: str
    status: str
    progress: int
    current_step: str
    message: str
    created_at: datetime
    updated_at: datetime

class ScanResults(BaseModel):
    """Complete scan results"""
    scan_id: str
    status: str
    progress: int
    results: Optional[Dict] = None
    error: Optional[str] = None
    created_at: datetime
    completed_at: Optional[datetime] = None

# Global scanner instances
scanners = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize scanner instances on startup"""
    global scanners
    
    logger.info("Initializing GEO Scanner components...")
    
    try:
        scanners = {
            'technical': TechnicalScanner(),
            'description_generator': AIDescriptionGenerator(),
            'competitor_finder': CompetitorFinder(),
            'prompt_generator': PromptGenerator(),
            'response_collector': AIResponseCollector(),
            'response_parser': None,  # Will be initialized per scan
            'report_generator': ReportGenerator(),
            'email_sender': EmailSender()
        }
        
        logger.info("✅ All scanner components initialized successfully")
        yield
        
    except Exception as e:
        logger.error(f"❌ Failed to initialize scanners: {str(e)}")
        raise
    finally:
        logger.info("Shutting down GEO Scanner...")

# Create FastAPI app
app = FastAPI(
    title="GEO Scanner API",
    description="AI Search Visibility Scanner",
    version="1.0.0",
    lifespan=lifespan
)

# Add custom middleware (order matters - added in reverse of execution)
app.add_middleware(GZipMiddleware, minimum_size=1000)  # Compress responses > 1KB
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(RequestIDMiddleware)
app.add_middleware(RequestLoggingMiddleware)

# CORS middleware
cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register exception handlers
app.add_exception_handler(GEOScannerException, geo_scanner_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

# Database dependency
async def get_db():
    """Get database session"""
    async with get_db_session() as session:
        yield session

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "GEO Scanner API is running", "status": "healthy"}

@app.get("/health")
async def simple_health_check():
    """Simple health check for monitoring"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/api/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "components": {
            "technical_scanner": "ready",
            "ai_description_generator": "ready", 
            "competitor_finder": "ready",
            "prompt_generator": "ready",
            "ai_response_collector": "ready",
            "response_parser": "ready",
            "report_generator": "ready",
            "email_sender": "ready"
        }
    }

@app.get("/version")
async def get_version():
    """Get API version information"""
    return {
        "version": "1.0.0",
        "build_date": "2025-10-21",
        "environment": os.getenv("ENVIRONMENT", "development"),
        "api_name": "GEO Scanner API"
    }

@app.post("/api/scan/init")
async def initiate_scan(
    request: ScanRequest,
    background_tasks: BackgroundTasks
):
    """
    Initiate a new GEO scan
    
    Creates a scan record and starts background processing
    """
    try:
        # Check rate limit
        allowed, message = rate_limiter.check_rate_limit(request.email)
        if not allowed:
            raise HTTPException(status_code=429, detail=message)
        
        # Validate and sanitize inputs
        if not validate_email(request.email):
            raise HTTPException(status_code=400, detail="Invalid email format")
        
        if not validate_url(request.website_url):
            raise HTTPException(status_code=400, detail="Invalid website URL format")
        
        # Record scan for rate limiting
        rate_limiter.record_scan(request.email)
        
        # Generate unique scan ID
        scan_id = str(uuid.uuid4())
        
        # Create scan record
        from models import create_scan_record
        scan = await create_scan_record(
            scan_id=scan_id,
            website_url=request.website_url,
            company_name=request.company_name,
            contact_email=request.email,
            contact_name=request.company_name,  # Use company name as contact name
            industry=None  # Not provided in new structure
        )
        
        # Start background processing
        background_tasks.add_task(process_scan, scan_id, request)
        
        logger.info(f"🚀 Scan initiated: {scan_id} for {request.company_name}")
        
        return {
            "scan_id": scan_id,
            "status": "initiated",
            "message": "Scan started successfully",
            "estimated_completion": "5-10 minutes"
        }
        
    except Exception as e:
        logger.error(f"❌ Failed to initiate scan: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to initiate scan: {str(e)}")

@app.get("/api/scan/{scan_id}")
async def get_scan_status(scan_id: str):
    """
    Get current status of a scan
    
    Returns progress, current step, and results if complete
    """
    try:
        from models import AsyncSessionLocal, Scan, ScanResult
        from sqlalchemy import select
        
        async with AsyncSessionLocal() as db:
            # Get scan status
            result = await db.execute(select(Scan).where(Scan.id == scan_id))
            scan = result.scalar_one_or_none()
            if not scan:
                raise HTTPException(status_code=404, detail="Scan not found")
            
            # Get results if scan is complete
            results = None
            if scan.status == "complete":
                result = await db.execute(select(ScanResult).where(ScanResult.id == scan_id))
                scan_results = result.scalar_one_or_none()
                if scan_results:
                    results = scan_results.results
            
            return ScanStatus(
                scan_id=scan.id,
                status=scan.status,
                progress=scan.progress,
                current_step=scan.current_step,
                message=scan.message or "Processing...",
                created_at=scan.created_at,
                updated_at=scan.updated_at
            )
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Failed to get scan status: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get scan status: {str(e)}")

@app.post("/api/generate-description")
async def generate_description(request: dict):
    """
    Generate AI description for a business
    
    Takes brand name and website URL, returns AI-generated description
    """
    try:
        brand_name = request.get('brand_name', '')
        website_url = request.get('website_url', '')
        industry_hints = request.get('industry_hints', '')
        
        if not brand_name or not website_url:
            raise HTTPException(status_code=400, detail="Brand name and website URL are required")
        
        # Validate URL
        if not validate_url(website_url):
            raise HTTPException(status_code=400, detail="Invalid website URL format")
        
        # Use the AI description generator
        description_generator = scanners['description_generator']
        description = await description_generator.generate_description(brand_name, website_url, industry_hints)
        
        logger.info(f"✅ Generated AI description for {brand_name}")
        
        return {
            "description": description,
            "brand_name": brand_name,
            "website_url": website_url
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Failed to generate description: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to generate description: {str(e)}")

@app.post("/api/find-competitors")
async def find_competitors(request: dict):
    """
    Find competitors using AI
    
    Takes business description and returns AI-suggested competitors
    """
    try:
        description = request.get('description', '')
        
        if not description:
            raise HTTPException(status_code=400, detail="Description is required")
        
        # Use the competitor finder
        competitor_finder = scanners['competitor_finder']
        competitors = await competitor_finder.find_competitors(
            brand_name="Business",  # Generic brand name since we only have description
            description=description
        )
        
        logger.info(f"✅ Found {len(competitors)} competitors")
        
        return {
            "competitors": competitors,
            "description": description
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Failed to find competitors: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to find competitors: {str(e)}")

@app.get("/api/scan/{scan_id}/results")
async def get_scan_results(scan_id: str):
    """
    Get complete scan results
    
    Returns full results including PDF report
    """
    try:
        from models import AsyncSessionLocal
        async with AsyncSessionLocal() as db:
            scan = await db.get(Scan, scan_id)
            if not scan:
                raise HTTPException(status_code=404, detail="Scan not found")
            
            if scan.status != "complete":
                raise HTTPException(status_code=400, detail="Scan not complete yet")
            
            scan_results = await db.get(ScanResult, scan_id)
            if not scan_results:
                raise HTTPException(status_code=404, detail="Results not found")
            
            return ScanResults(
                scan_id=scan.id,
                status=scan.status,
                progress=scan.progress,
                results=scan_results.results,
                created_at=scan.created_at,
                completed_at=scan.completed_at
            )
            
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Failed to get scan results: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to get scan results: {str(e)}")

async def process_scan(scan_id: str, request: ScanRequest):
    """
    Main scan processing workflow
    
    Orchestrates all scanner components in sequence
    """
    logger.info(f"🔄 Starting scan processing for {scan_id}")
    
    try:
        # Step 1: Technical Scanner
        await update_scan_status(scan_id, "analyzing_website", 10, "Running technical analysis...")
        technical_results = await run_technical_scan(request.website_url)
        await save_scan_data(scan_id, "technical_scan", technical_results)
        await update_scan_status(scan_id, "analyzing_website", 25, "Technical analysis complete")
        
        # Step 2: Use provided description
        await update_scan_status(scan_id, "generating_description", 30, "Using provided description...")
        description = request.description
        await save_scan_data(scan_id, "description", description)
        await update_scan_status(scan_id, "generating_description", 40, "Description ready")
        
        # Step 3: Use provided competitors
        await update_scan_status(scan_id, "finding_competitors", 45, "Using provided competitors...")
        competitors = request.competitors
        await save_scan_data(scan_id, "competitors", competitors)
        await update_scan_status(scan_id, "finding_competitors", 55, "Competitors ready")
        
        # Step 4: Prompt Generation
        await update_scan_status(scan_id, "generating_prompts", 60, "Generating search prompts...")
        prompts = await run_prompt_generation(description, "", competitors)
        await save_scan_data(scan_id, "prompts", prompts)
        await update_scan_status(scan_id, "generating_prompts", 65, "Prompts generated")
        
        # Step 5: AI Response Collection
        await update_scan_status(scan_id, "testing_ai_models", 70, "Testing AI models...")
        ai_responses = await run_ai_response_collection(prompts)
        await save_scan_data(scan_id, "ai_responses", ai_responses)
        await update_scan_status(scan_id, "testing_ai_models", 85, "AI responses collected")
        
        # Step 6: Response Analysis
        await update_scan_status(scan_id, "analyzing_responses", 90, "Analyzing responses...")
        # Extract competitor names from competitor objects
        competitor_names = [comp.get('name', comp) if isinstance(comp, dict) else comp for comp in competitors]
        analysis_results = await run_response_analysis(ai_responses, request.company_name, competitor_names)
        await save_scan_data(scan_id, "analysis", analysis_results)
        await update_scan_status(scan_id, "analyzing_responses", 95, "Analysis complete")
        
        # Step 7: Generate Report
        await update_scan_status(scan_id, "generating_report", 98, "Generating PDF report...")
        report_data = await generate_final_report(scan_id, technical_results, analysis_results, request)
        await save_scan_data(scan_id, "final_report", report_data)
        
        # Step 8: Complete
        await update_scan_status(scan_id, "complete", 100, "Scan completed successfully")
        
        logger.info(f"✅ Scan completed successfully: {scan_id}")
        
    except Exception as e:
        logger.error(f"❌ Scan failed: {scan_id} - {str(e)}")
        await update_scan_status(scan_id, "failed", 0, f"Scan failed: {str(e)}")

async def run_technical_scan(url: str) -> Dict:
    """Run technical scanner"""
    try:
        logger.info(f"🔍 Running technical scan for {url}")
        results = scanners['technical'].scan(url)
        logger.info(f"✅ Technical scan complete - Score: {results.get('overall_score', 0)}/100")
        return results
    except Exception as e:
        logger.error(f"❌ Technical scan failed: {str(e)}")
        raise

async def run_description_generation(company_name: str, url: str, industry: str) -> str:
    """Generate AI business description"""
    try:
        logger.info(f"📝 Generating description for {company_name}")
        description = await scanners['description_generator'].generate_description(
            company_name, url, industry
        )
        logger.info(f"✅ Description generated: {len(description)} characters")
        return description
    except Exception as e:
        logger.error(f"❌ Description generation failed: {str(e)}")
        raise

async def run_competitor_discovery(description: str, industry: str) -> List[str]:
    """Find competitors"""
    try:
        logger.info("🔍 Finding competitors...")
        competitors = await scanners['competitor_finder'].find_competitors(description, industry)
        logger.info(f"✅ Found {len(competitors)} competitors")
        return competitors
    except Exception as e:
        logger.error(f"❌ Competitor discovery failed: {str(e)}")
        raise

async def run_prompt_generation(description: str, industry: str, competitors: List[str]) -> List[str]:
    """Generate search prompts"""
    try:
        logger.info("📋 Generating search prompts...")
        prompts = scanners['prompt_generator'].generate_prompts(description, industry, competitors)
        logger.info(f"✅ Generated {len(prompts)} prompts")
        return prompts
    except Exception as e:
        logger.error(f"❌ Prompt generation failed: {str(e)}")
        raise

async def run_ai_response_collection(prompts: List[str]) -> List[Dict]:
    """Collect responses from AI models"""
    try:
        logger.info(f"🤖 Testing {len(prompts)} prompts across AI models...")
        responses = await scanners['response_collector'].batch_test(prompts)
        logger.info(f"✅ Collected {len(responses)} AI responses")
        return responses
    except Exception as e:
        logger.error(f"❌ AI response collection failed: {str(e)}")
        raise

async def run_response_analysis(ai_responses: List[Dict], company_name: str, competitors: List[str]) -> Dict:
    """Analyze AI responses"""
    try:
        logger.info("📊 Analyzing AI responses...")
        
        # Initialize response parser
        parser = ResponseParser(company_name, competitors)
        
        # Parse all responses
        parsed_responses = []
        for response_data in ai_responses:
            if response_data.get('success'):
                parsed = parser.parse_response(
                    response_data['results']['chatgpt'] or response_data['results']['claude'] or response_data['results']['perplexity'],
                    response_data.get('model', 'unknown'),
                    response_data.get('prompt', '')
                )
                parsed_responses.append(parsed)
        
        # Calculate share of voice
        sov_metrics = parser.calculate_share_of_voice(parsed_responses)
        
        logger.info(f"✅ Analysis complete - Mention rate: {sov_metrics.get('overall_mention_rate', 0)}%")
        return {
            "parsed_responses": parsed_responses,
            "share_of_voice": sov_metrics,
            "sample_responses": ai_responses[:3]  # Top 3 for report
        }
    except Exception as e:
        logger.error(f"❌ Response analysis failed: {str(e)}")
        raise

async def generate_final_report(scan_id: str, technical_results: Dict, analysis_results: Dict, request: ScanRequest) -> Dict:
    """Generate final PDF report"""
    try:
        logger.info("📄 Generating PDF report...")
        
        # Combine all data for report
        report_data = {
            "brand_name": request.company_name,
            "share_of_voice": analysis_results.get("share_of_voice", {}),
            "technical_scan": technical_results,
            "sample_responses": analysis_results.get("sample_responses", [])
        }
        
        # Generate PDF
        pdf_bytes = scanners['report_generator'].generate_report(report_data)
        
        # Send email with report
        scan_summary = {
            "share_of_voice": analysis_results.get("share_of_voice", {}).get("overall_mention_rate", 0),
            "geo_score": technical_results.get("overall_score", 0),
            "issues_count": len(technical_results.get("critical_issues", [])),
            "competitors_ahead": len(analysis_results.get("share_of_voice", {}).get("competitor_sov", {})),
            "competitor_citations": 3  # Placeholder calculation
        }
        
        email_sent = scanners['email_sender'].send_report_email(
            to_email=request.email,
            company_name=request.company_name,
            first_name=request.company_name,  # Use company name as first name
            report_pdf=pdf_bytes,
            scan_summary=scan_summary
        )
        
        logger.info(f"✅ Report generated and email sent: {email_sent}")
        
        return {
            "pdf_size": len(pdf_bytes),
            "email_sent": email_sent,
            "report_data": report_data
        }
    except Exception as e:
        logger.error(f"❌ Report generation failed: {str(e)}")
        raise

async def update_scan_status(scan_id: str, status: str, progress: int, message: str):
    """Update scan status in database"""
    try:
        from models import update_scan_status as db_update_scan_status
        success = await db_update_scan_status(
            scan_id=scan_id,
            status=status,
            progress=progress,
            current_step=status,
            message=message
        )
        if success:
            logger.info(f"📊 Updated scan {scan_id}: {status} ({progress}%)")
        else:
            logger.error(f"❌ Failed to update scan status for {scan_id}")
    except Exception as e:
        logger.error(f"❌ Failed to update scan status: {str(e)}")

async def save_scan_data(scan_id: str, data_type: str, data: any):
    """Save scan data to database"""
    try:
        from models import save_scan_results
        success = await save_scan_results(scan_id, {data_type: data})
        if success:
            logger.info(f"💾 Saved {data_type} data for scan {scan_id}")
        else:
            logger.error(f"❌ Failed to save {data_type} data for scan {scan_id}")
    except Exception as e:
        logger.error(f"❌ Failed to save scan data: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )   