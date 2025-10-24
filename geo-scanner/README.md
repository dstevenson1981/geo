# GEO Scanner - AI Search Visibility Platform

> **Get cited in ChatGPT, Claude, and Perplexity. Outrank your competitors in the age of AI search.**

A comprehensive AI Search Visibility Scanner that analyzes your website's presence across major AI models, identifies optimization opportunities, and generates actionable reports.

---

## 🎯 What It Does

GEO Scanner performs an 8-step analysis to measure and improve your visibility in AI-powered search:

1. **Technical Analysis** - Scans your website for AI optimization (HTTPS, sitemaps, structured data, llms.txt)
2. **AI Description** - Generates your business description using GPT-4
3. **Competitor Discovery** - Identifies your top 6 competitors automatically
4. **Prompt Generation** - Creates 15 realistic search queries using real data
5. **AI Model Testing** - Tests queries across ChatGPT, Claude, and Perplexity
6. **Response Analysis** - Parses mentions, citations, rankings, and sentiment
7. **Report Generation** - Creates professional PDF reports with charts
8. **Email Delivery** - Sends reports automatically via Resend

---

## 🌟 Key Features

### For Users
- ✅ **Complete Automation** - Enter URL, get report in 5-10 minutes
- 📊 **Share of Voice** - See how often you're mentioned vs competitors
- 🏆 **Competitive Analysis** - Compare your AI visibility to competitors
- 📈 **Technical GEO Score** - Comprehensive website optimization score
- 📧 **Email Reports** - Professional PDF reports delivered automatically
- 💡 **Actionable Insights** - Specific recommendations to improve visibility

### For Developers
- 🚀 **FastAPI Backend** - Modern async Python framework
- ⚛️ **React Frontend** - Vite + Tailwind CSS for rapid development
- 🗄️ **Async Database** - SQLite (dev) / PostgreSQL (prod) with SQLAlchemy
- 🤖 **Multi-AI Integration** - OpenAI, Anthropic, Perplexity APIs
- 📄 **PDF Generation** - ReportLab with charts (Matplotlib)
- ✉️ **Email Service** - Resend integration
- 🔄 **Background Processing** - Real-time progress tracking
- 🔍 **Comprehensive Logging** - Full observability

---

## 📸 Screenshots

### Landing Page
Beautiful, modern landing page with client logos and social proof.

### Onboarding Flow
3-step onboarding: Brand → Description → Competitors

### Processing Screen
Real-time progress tracking with status updates

### Results Dashboard
Comprehensive results with scores, charts, and insights

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- API Keys (OpenAI, Anthropic, Perplexity, Resend)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/geo-scanner.git
cd geo-scanner

# Backend setup
cd backend
pip install -r requirements.txt
python init_db.py

# Frontend setup
cd ../frontend
npm install

# Configure environment
cp .env.example .env
# Edit .env with your API keys
```

### Running Locally

```bash
# Terminal 1 - Backend
cd backend
python start_server.py

# Terminal 2 - Frontend
cd frontend
npm run dev
```

Visit http://localhost:5173 to use the app!

See [QUICKSTART.md](QUICKSTART.md) for detailed instructions.

---

## 📚 Documentation

- **[Quick Start Guide](QUICKSTART.md)** - Get started in 5 minutes
- **[Deployment Guide](DEPLOYMENT.md)** - Production deployment
- **[Backend README](backend/README.md)** - API documentation
- **[API Docs](http://localhost:8000/docs)** - Interactive API documentation

---

## 🏗️ Architecture

### Tech Stack

#### Frontend
- **React 18** - UI framework
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Utility-first styling
- **Lucide React** - Icon library
- **Axios** - HTTP client

#### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM with async support
- **Pydantic** - Data validation
- **aiosqlite** - Async SQLite driver
- **OpenAI** - GPT-4 integration
- **Anthropic** - Claude integration
- **Perplexity** - Search AI integration
- **Resend** - Email delivery
- **ReportLab** - PDF generation
- **Matplotlib** - Chart generation

### Project Structure

```
geo-scanner/
├── frontend/               # React application
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── App.jsx        # Main app component
│   │   └── main.jsx       # Entry point
│   ├── package.json       # Node dependencies
│   └── vite.config.js     # Vite configuration
│
├── backend/               # FastAPI application
│   ├── api/
│   │   └── main.py        # Main API orchestrator
│   ├── scanners/          # Scanner components
│   │   ├── technical_scanner.py
│   │   ├── ai_description_generator.py
│   │   ├── competitor_finder.py
│   │   ├── prompt_generator.py
│   │   ├── ai_response_collector.py
│   │   └── response_parser.py
│   ├── utils/             # Utilities
│   │   ├── report_generator.py
│   │   └── email_sender.py
│   ├── models.py          # Database models
│   ├── requirements.txt   # Python dependencies
│   └── start_server.py    # Server startup
│
├── .env                   # Environment variables
├── README.md              # This file
├── QUICKSTART.md          # Quick start guide
└── DEPLOYMENT.md          # Deployment guide
```

---

## 🔄 Workflow

The scanner follows a structured 8-step process:

```
User Input
    ↓
1. Technical Scanner (10-25%)
   → Website analysis
    ↓
2. AI Description (30-40%)
   → GPT-4 generates description
    ↓
3. Competitor Discovery (45-55%)
   → Find top competitors
    ↓
4. Prompt Generation (60-65%)
   → Create search queries
    ↓
5. AI Response Collection (70-85%)
   → Query ChatGPT, Claude, Perplexity
    ↓
6. Response Analysis (90-95%)
   → Parse mentions, citations, sentiment
    ↓
7. Report Generation (98%)
   → Generate PDF with charts
    ↓
8. Email Delivery (100%)
   → Send report to user
```

---

## 📊 Sample Results

### Share of Voice
- **Your Brand:** 18.2%
- **Competitor A:** 25.0%
- **Competitor B:** 18.2%
- **Competitor C:** 16.7%

### Technical GEO Score
- **Overall:** 75/100
- **Infrastructure:** 80/100
- **Structured Data:** 70/100
- **Content Quality:** 75/100
- **Authority Signals:** 65/100
- **AI Registration:** 60/100

### Key Insights
- 🚨 Missing Organization schema markup
- 🚨 Missing llms.txt file
- ⚠️ Content complexity may reduce AI readability
- ✅ HTTPS enabled
- ✅ XML sitemap present

---

## 🔌 API Endpoints

### Core Endpoints

```bash
# Initiate a scan
POST /api/scan/init
{
  "website_url": "https://example.com",
  "company_name": "Example Corp",
  "contact_email": "user@example.com",
  "contact_name": "John Doe",
  "industry": "Technology"
}

# Get scan status
GET /api/scan/{scan_id}

# Get results
GET /api/scan/{scan_id}/results

# Health check
GET /api/health
```

See full API documentation at http://localhost:8000/docs

---

## 🧪 Testing

```bash
# Test all components
cd backend
python test_workflow.py

# Test individual scanners
python -c "from scanners.technical_scanner import TechnicalScanner; ..."

# Test API
curl http://localhost:8000/api/health
```

---

## 🚀 Deployment

### Docker (Recommended)

```bash
docker-compose up -d
```

### Cloud Platforms
- **Railway** - One-click deployment
- **Vercel** (Frontend) + **Railway** (Backend)
- **Heroku** - Traditional PaaS
- **AWS/GCP/Azure** - Enterprise deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

---

## 🔒 Security

- ✅ Input validation with Pydantic
- ✅ SQL injection prevention with SQLAlchemy
- ✅ CORS configuration
- ✅ Environment variable protection
- ✅ API key rotation support
- ✅ HTTPS enforcement (production)

---

## 📈 Performance

- **Scan Duration:** 5-10 minutes
- **API Response Time:** <200ms (excluding AI calls)
- **Database Queries:** Optimized with async operations
- **Rate Limiting:** Built-in for AI APIs
- **Background Processing:** Non-blocking scan execution

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests
5. Submit a pull request

---

## 📝 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgments

- **OpenAI** - GPT-4 API
- **Anthropic** - Claude API
- **Perplexity** - Search API
- **Resend** - Email delivery
- **FastAPI** - Web framework
- **React** - UI framework

---

## 📞 Support

- **Documentation:** See docs in this repository
- **Issues:** Open an issue on GitHub
- **Email:** support@axilot.com

---

## 🎯 Roadmap

### Phase 1 (Current)
- ✅ Complete workflow implementation
- ✅ PDF report generation
- ✅ Email delivery
- ✅ Multi-AI testing

### Phase 2 (Next)
- 🔄 User authentication
- 🔄 Saved scans dashboard
- 🔄 Historical tracking
- 🔄 Custom branding

### Phase 3 (Future)
- 📋 Scheduled scans
- 📋 Team collaboration
- 📋 Advanced analytics
- 📋 API webhooks

---

## 💡 Use Cases

### For Marketing Teams
- Track AI search visibility over time
- Compare against competitors
- Identify content gaps
- Optimize for AI citations

### For SEO Agencies
- Offer GEO audits to clients
- Generate professional reports
- Track client progress
- Demonstrate ROI

### For Businesses
- Understand AI search presence
- Improve brand visibility
- Get actionable recommendations
- Stay ahead of competitors

---

## 🌟 Why GEO Matters

Traditional SEO is changing. AI models like ChatGPT, Claude, and Perplexity are becoming the new search engines. Getting cited in these models is crucial for:

- **Brand Awareness** - Be discovered by potential customers
- **Competitive Advantage** - Outrank competitors in AI responses
- **Trust Building** - Citations signal authority and credibility
- **Traffic Generation** - AI citations drive qualified traffic

**GEO Scanner helps you win in this new era of AI-powered search.**

---

## 🎉 Get Started

Ready to improve your AI search visibility?

```bash
git clone https://github.com/yourusername/geo-scanner.git
cd geo-scanner
# Follow QUICKSTART.md
```

---

**Built with ❤️ by Axilot**

Get cited. Outrank competitors. Win in AI search.