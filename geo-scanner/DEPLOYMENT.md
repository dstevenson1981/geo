# GEO Scanner - Deployment Guide

Production deployment guide for the GEO Scanner application.

## 🚀 Deployment Options

### Option 1: Docker Deployment (Recommended)
### Option 2: Cloud Platform (Heroku, Railway, Render)
### Option 3: VPS/Dedicated Server (DigitalOcean, AWS, etc.)

---

## 🐳 Docker Deployment

### Backend Dockerfile

Create `backend/Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Frontend Dockerfile

Create `frontend/Dockerfile`:
```dockerfile
FROM node:18-alpine as build

WORKDIR /app

# Copy package files
COPY package*.json ./
RUN npm ci

# Copy source and build
COPY . .
RUN npm run build

# Production image
FROM nginx:alpine

# Copy built files
COPY --from=build /app/dist /usr/share/nginx/html

# Copy nginx config
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

### Docker Compose

Create `docker-compose.yml` in root:
```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - PERPLEXITY_API_KEY=${PERPLEXITY_API_KEY}
      - RESEND_API_KEY=${RESEND_API_KEY}
      - DATABASE_URL=postgresql://geo_user:geo_pass@db:5432/geo_scanner
      - FRONTEND_URL=${FRONTEND_URL}
    depends_on:
      - db
    volumes:
      - ./backend:/app
    restart: unless-stopped

  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend
    restart: unless-stopped

  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=geo_user
      - POSTGRES_PASSWORD=geo_pass
      - POSTGRES_DB=geo_scanner
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

volumes:
  postgres_data:
```

### Deploy with Docker Compose

```bash
# Build and start all services
docker-compose up -d

# Check logs
docker-compose logs -f

# Stop services
docker-compose down
```

---

## ☁️ Railway Deployment

### Backend Deployment

1. **Create Railway account** at railway.app
2. **New Project** → **Deploy from GitHub**
3. **Select your repository**
4. **Configure:**
   - Root Directory: `backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn api.main:app --host 0.0.0.0 --port $PORT`

5. **Add Environment Variables:**
   ```
   OPENAI_API_KEY=your_key
   ANTHROPIC_API_KEY=your_key
   PERPLEXITY_API_KEY=your_key
   RESEND_API_KEY=your_key
   DATABASE_URL=your_postgres_url
   FRONTEND_URL=your_frontend_url
   ```

6. **Add PostgreSQL database** from Railway marketplace

### Frontend Deployment

1. **New Service** in same project
2. **Configure:**
   - Root Directory: `frontend`
   - Build Command: `npm install && npm run build`
   - Start Command: `npm run preview`

---

## 🌐 Vercel + Railway

### Frontend on Vercel

1. **Create Vercel account** at vercel.com
2. **Import Git Repository**
3. **Configure:**
   - Framework: Vite
   - Root Directory: `frontend`
   - Build Command: `npm run build`
   - Output Directory: `dist`

4. **Environment Variables:**
   ```
   VITE_API_URL=your_backend_url
   ```

### Backend on Railway (see above)

---

## 🔧 Environment Configuration

### Production .env

```bash
# API Keys (REQUIRED)
OPENAI_API_KEY=sk-proj-...
ANTHROPIC_API_KEY=sk-ant-api03-...
PERPLEXITY_API_KEY=pplx-...
RESEND_API_KEY=re_...

# Database (PostgreSQL for production)
DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/dbname

# Environment
ENVIRONMENT=production
FRONTEND_URL=https://your-frontend-domain.com
BACKEND_URL=https://your-backend-domain.com

# Optional: Custom domain for emails
EMAIL_FROM=reports@yourdomain.com
```

### Security Checklist

- [ ] Use PostgreSQL instead of SQLite
- [ ] Set strong database password
- [ ] Enable HTTPS/SSL
- [ ] Configure CORS for specific domains only
- [ ] Rotate API keys regularly
- [ ] Set up monitoring and alerts
- [ ] Enable rate limiting
- [ ] Configure firewall rules
- [ ] Set up automated backups
- [ ] Use environment variables for all secrets

---

## 📊 Database Migration to PostgreSQL

### Install asyncpg

```bash
pip install asyncpg psycopg2-binary
```

### Update DATABASE_URL

```python
# For async operations
DATABASE_URL = "postgresql+asyncpg://user:pass@host:5432/dbname"
```

### Run Migrations

```bash
python init_db.py
```

---

## 🔍 Monitoring Setup

### Health Checks

Configure your platform to ping:
```
https://your-backend.com/api/health
```

Expected response:
```json
{
  "status": "healthy",
  "timestamp": "2025-01-01T00:00:00",
  "components": {
    "technical_scanner": "ready",
    ...
  }
}
```

### Logging

Add structured logging:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

### Error Tracking

Integrate Sentry:
```bash
pip install sentry-sdk

# In main.py
import sentry_sdk
sentry_sdk.init(dsn="your-sentry-dsn")
```

---

## 🚦 Performance Optimization

### Backend

1. **Use multiple workers:**
   ```bash
   uvicorn api.main:app --workers 4
   ```

2. **Enable caching:**
   - Add Redis for session storage
   - Cache AI responses
   - Cache competitor data

3. **Database optimization:**
   - Add indexes on frequently queried fields
   - Use connection pooling
   - Enable query caching

### Frontend

1. **Build optimization:**
   - Enable production mode
   - Minify assets
   - Enable gzip compression

2. **CDN integration:**
   - Serve static assets via CDN
   - Enable browser caching

---

## 🔄 CI/CD Setup

### GitHub Actions

Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
      - name: Run tests
        run: |
          cd backend
          python test_workflow.py

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to Railway
        # Add your deployment steps
```

---

## 📈 Scaling Considerations

### Horizontal Scaling

1. **Load Balancer** - Distribute traffic across multiple backend instances
2. **Worker Processes** - Use Celery for background tasks
3. **Database Replicas** - Read replicas for heavy queries
4. **Caching Layer** - Redis for frequent queries

### Vertical Scaling

1. **Increase server resources** (CPU, RAM)
2. **Optimize database queries**
3. **Use faster storage** (SSD)

---

## 🛡️ Security Best Practices

1. **API Security:**
   - Implement rate limiting
   - Add API authentication
   - Validate all inputs
   - Sanitize user data

2. **Database Security:**
   - Use SSL connections
   - Regular backups
   - Encrypt sensitive data
   - Implement row-level security

3. **Infrastructure:**
   - Keep dependencies updated
   - Use security headers
   - Enable HTTPS only
   - Configure firewall

---

## 📦 Backup Strategy

### Automated Backups

```bash
# Daily database backup
0 2 * * * pg_dump $DATABASE_URL > backup_$(date +\%Y\%m\%d).sql

# Upload to S3
aws s3 cp backup_*.sql s3://your-backup-bucket/
```

### Disaster Recovery

1. Keep backups in multiple locations
2. Test restore procedures regularly
3. Document recovery steps
4. Set up monitoring alerts

---

## ✅ Pre-Launch Checklist

- [ ] All tests passing
- [ ] Environment variables configured
- [ ] Database migrations complete
- [ ] HTTPS enabled
- [ ] CORS configured correctly
- [ ] API keys rotated
- [ ] Monitoring set up
- [ ] Backups automated
- [ ] Error tracking enabled
- [ ] Load testing completed
- [ ] Security audit passed
- [ ] Documentation updated

---

## 🚀 Launch!

1. **Final testing** - Run complete scan test
2. **Monitor logs** - Watch for errors
3. **Check metrics** - Response times, error rates
4. **User testing** - Beta test with real users
5. **Gradual rollout** - Start with limited traffic

---

## 📞 Post-Deployment

- Monitor error rates and performance
- Set up alerts for critical issues
- Review logs daily
- Optimize based on usage patterns
- Collect user feedback
- Plan improvements

Your GEO Scanner is now production-ready! 🎉

