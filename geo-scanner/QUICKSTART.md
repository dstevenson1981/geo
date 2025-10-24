# GEO Scanner - Quick Start Guide

Get your AI Search Visibility Scanner up and running in 5 minutes.

## 🚀 Quick Setup

### 1. Install Dependencies

```bash
# Backend
cd geo-scanner/backend
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install
```

### 2. Configure Environment

```bash
# Copy and edit .env file
cd ..
cp .env.example .env
# Edit .env with your API keys
```

Your `.env` should have:
```bash
# API Keys
OPENAI_API_KEY=sk-proj-...
ANTHROPIC_API_KEY=sk-ant-api03-...
PERPLEXITY_API_KEY=pplx-...
RESEND_API_KEY=re_...

# Database
DATABASE_URL=sqlite+aiosqlite:///./geo_scanner.db

# Environment
ENVIRONMENT=development
FRONTEND_URL=http://localhost:5173
BACKEND_URL=http://localhost:8000
```

### 3. Initialize Database

```bash
cd backend
python init_db.py
```

### 4. Start Backend

```bash
python start_server.py
# Backend running at http://localhost:8000
```

### 5. Start Frontend

```bash
cd ../frontend
npm run dev
# Frontend running at http://localhost:5173
```

## 🎯 Usage

### Via Web UI
1. Open http://localhost:5173
2. Enter company details
3. Wait for scan to complete (5-10 minutes)
4. Receive PDF report via email

### Via API

**Start a scan:**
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

**Check status:**
```bash
curl "http://localhost:8000/api/scan/{scan_id}"
```

**Get results:**
```bash
curl "http://localhost:8000/api/scan/{scan_id}/results"
```

## 📊 What Gets Scanned

1. **Technical Analysis** - HTTPS, sitemaps, structured data, llms.txt
2. **AI Description** - Auto-generated business description
3. **Competitor Discovery** - Find top competitors automatically
4. **Prompt Generation** - 15 realistic search queries
5. **AI Model Testing** - Query ChatGPT, Claude, Perplexity
6. **Response Analysis** - Parse mentions, citations, sentiment
7. **Report Generation** - Professional PDF with charts
8. **Email Delivery** - Automated report delivery

## 🔍 Monitoring

- **API Health:** http://localhost:8000/api/health
- **API Docs:** http://localhost:8000/docs
- **Backend Logs:** Check terminal running backend
- **Database:** `geo_scanner.db` in backend directory

## 🛠️ Troubleshooting

### Backend won't start
```bash
# Check Python version (3.11+ required)
python --version

# Reinstall dependencies
pip install -r requirements.txt

# Check .env file exists
ls -la .env
```

### Frontend won't start
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Check Node version (18+ required)
node --version
```

### Scans fail
```bash
# Check API keys in .env
cat .env | grep API_KEY

# Check backend logs
# Look for errors in terminal

# Test individual components
python test_workflow.py
```

### Database issues
```bash
# Reinitialize database
rm geo_scanner.db
python init_db.py
```

## 📋 System Requirements

- **Python:** 3.11 or higher
- **Node.js:** 18 or higher
- **RAM:** 2GB minimum
- **Disk:** 500MB for dependencies

## 🎉 Next Steps

1. **Test the scanner** with your company website
2. **Review the PDF report** for insights
3. **Configure email templates** in `utils/email_sender.py`
4. **Customize the frontend** in `frontend/src/`
5. **Deploy to production** (see deployment guide)

## 📚 Documentation

- **Backend API:** http://localhost:8000/docs
- **Backend README:** `backend/README.md`
- **Component Docs:** Individual files in `backend/scanners/`
- **Database Schema:** `backend/models.py`

## 💡 Tips

- **First scan takes longer** due to AI model initialization
- **Scans run in background** - you can close the browser
- **Email required** for PDF delivery
- **API keys must be valid** - test with small queries first
- **Rate limits apply** - max 10 requests/minute per API

## 🚨 Common Errors

**"API key not found"**
→ Check your `.env` file has all required keys

**"Database error"**
→ Run `python init_db.py` to initialize

**"Import error"**
→ Run `pip install -r requirements.txt`

**"Port already in use"**
→ Kill process or change port in startup script

## 📞 Support

If you encounter issues:
1. Check the logs in terminal
2. Verify all API keys are valid
3. Test individual components
4. Review error messages carefully

## ✅ Verification Checklist

Before running your first scan:
- [ ] All dependencies installed
- [ ] `.env` file configured with API keys
- [ ] Database initialized
- [ ] Backend running on port 8000
- [ ] Frontend running on port 5173
- [ ] API health check passes
- [ ] Test workflow runs successfully

Ready? Start scanning! 🚀