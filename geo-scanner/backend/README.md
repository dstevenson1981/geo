# GEO Scanner Backend

Complete AI Search Visibility Scanner with FastAPI backend, async processing, and comprehensive reporting.

## 🚀 Features

- **Complete Workflow Orchestration**: 8-step scanning process with real-time progress tracking
- **AI-Powered Analysis**: Integration with OpenAI, Anthropic, and Perplexity APIs
- **Technical Scanning**: Comprehensive website analysis for AI optimization
- **Competitor Analysis**: Automated competitor discovery and comparison
- **PDF Report Generation**: Professional reports with charts and insights
- **Email Delivery**: Automated report delivery via Resend
- **Real-time Status**: Live progress updates and status tracking
- **Database Persistence**: SQLite with async support for scan data

## 📋 API Endpoints

### Core Endpoints
- `POST /api/scan/init` - Initiate a new scan
- `GET /api/scan/{scan_id}` - Get scan status and progress
- `GET /api/scan/{scan_id}/results` - Get complete scan results
- `GET /api/health` - System health check

### Utility Endpoints
- `GET /` - Root endpoint with basic info
- `GET /docs` - Interactive API documentation
- `GET /redoc` - Alternative API documentation

## 🔄 Workflow Process

The scanner follows an 8-step process with real-time progress tracking:

1. **Technical Scanner** (10-25%) - Analyze website for AI optimization
2. **AI Description Generation** (30-40%) - Generate business description using AI
3. **Competitor Discovery** (45-55%) - Find and analyze competitors
4. **Prompt Generation** (60-65%) - Create realistic search queries
5. **AI Response Collection** (70-85%) - Test queries across AI models
6. **Response Analysis** (90-95%) - Parse responses and calculate metrics
7. **Report Generation** (98%) - Create PDF report with insights
8. **Email Delivery** (100%) - Send report to user

## 🛠️ Installation

### Prerequisites
- Python 3.11+
- Virtual environment (recommended)

### Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys

# Initialize database
python -c "from models import init_db; import asyncio; asyncio.run(init_db())"
```

### Environment Variables
```bash
# API Keys
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
PERPLEXITY_API_KEY=your_perplexity_key
RESEND_API_KEY=your_resend_key

# Database
DATABASE_URL=sqlite+aiosqlite:///./geo_scanner.db

# Environment
ENVIRONMENT=development
FRONTEND_URL=http://localhost:5173
BACKEND_URL=http://localhost:8000
```

## 🚀 Running the Server

### Development Mode
```bash
# Using the startup script
python start_server.py

# Or directly with uvicorn
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode
```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 📊 Usage Examples

### Start a Scan
```bash
curl -X POST "http://localhost:8000/api/scan/init" \
  -H "Content-Type: application/json" \
  -d '{
    "website_url": "https://example.com",
    "company_name": "Example Corp",
    "contact_email": "user@example.com",
    "contact_name": "John Doe",
    "industry": "Technology"
  }'
```

### Check Scan Status
```bash
curl "http://localhost:8000/api/scan/{scan_id}"
```

### Get Results
```bash
curl "http://localhost:8000/api/scan/{scan_id}/results"
```

## 🏗️ Architecture

### Core Components
- **FastAPI App** (`api/main.py`) - Main application and API endpoints
- **Database Models** (`models.py`) - SQLAlchemy models for data persistence
- **Scanner Modules** (`scanners/`) - Individual scanning components
- **Utilities** (`utils/`) - Report generation and email delivery

### Scanner Components
- **TechnicalScanner** - Website technical analysis
- **AIDescriptionGenerator** - AI-powered business description
- **CompetitorFinder** - Competitor discovery and analysis
- **PromptGenerator** - Search query generation
- **AIResponseCollector** - Multi-model AI testing
- **ResponseParser** - Response analysis and metrics
- **ReportGenerator** - PDF report creation
- **EmailSender** - Automated email delivery

## 🔧 Configuration

### Database
- **Development**: SQLite with aiosqlite
- **Production**: PostgreSQL (recommended)
- **Migrations**: Automatic table creation on startup

### API Keys
- **OpenAI**: GPT-4 for content generation and analysis
- **Anthropic**: Claude for AI responses
- **Perplexity**: Search-focused AI responses
- **Resend**: Email delivery service

### Rate Limiting
- Built-in rate limiting for AI APIs
- Retry logic with exponential backoff
- Error handling and recovery

## 📈 Monitoring

### Health Checks
- System health endpoint: `/api/health`
- Component status monitoring
- Database connection validation
- API key validation

### Logging
- Structured logging with different levels
- Progress tracking for long-running scans
- Error logging with stack traces
- Performance metrics

## 🚨 Error Handling

### Scan Failures
- Graceful error handling at each step
- Retry logic for transient failures
- Database rollback on critical errors
- User notification of failures

### API Errors
- HTTP status codes for different error types
- Detailed error messages for debugging
- Validation errors for malformed requests
- Rate limiting responses

## 🔒 Security

### API Security
- CORS configuration for frontend access
- Input validation with Pydantic
- SQL injection prevention with SQLAlchemy
- Environment variable protection

### Data Protection
- No sensitive data in logs
- Secure API key storage
- Database connection security
- Email content sanitization

## 📚 Development

### Code Structure
```
backend/
├── api/
│   └── main.py              # FastAPI application
├── scanners/                # Scanner components
├── utils/                   # Utilities
├── models.py                # Database models
├── requirements.txt         # Dependencies
├── start_server.py         # Server startup script
└── README.md               # This file
```

### Adding New Scanners
1. Create new scanner class in `scanners/`
2. Implement required methods
3. Add to orchestrator in `api/main.py`
4. Update workflow steps
5. Test integration

### Database Schema
- **Scans**: Track scan progress and metadata
- **ScanResults**: Store scan data and results
- **EmailLogs**: Track email delivery status

## 🚀 Deployment

### Docker (Recommended)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Setup
- Set all required environment variables
- Configure database URL for production
- Set up proper logging
- Configure CORS for frontend

### Scaling
- Use multiple workers for production
- Consider Redis for session storage
- Implement database connection pooling
- Add monitoring and alerting

## 📞 Support

For issues or questions:
1. Check the logs for error details
2. Verify API key configuration
3. Test individual components
4. Check database connectivity

## 🎯 Next Steps

1. **Frontend Integration**: Connect React frontend
2. **Production Deployment**: Deploy to cloud platform
3. **Monitoring**: Add comprehensive monitoring
4. **Scaling**: Implement horizontal scaling
5. **Features**: Add advanced analytics and insights

