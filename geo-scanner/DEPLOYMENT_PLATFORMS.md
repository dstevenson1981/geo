

# Deployment Guide - Multiple Platforms

Complete deployment instructions for various cloud platforms.

---

## 🚀 Frontend Deployment

### Option 1: Vercel (Recommended for Frontend)

**1. Install Vercel CLI:**
```bash
npm install -g vercel
```

**2. Deploy:**
```bash
cd frontend
vercel
```

**3. Configure:**
- Framework Preset: Vite
- Build Command: `npm run build`
- Output Directory: `dist`
- Install Command: `npm install`

**4. Environment Variables:**
```
VITE_API_URL=https://your-backend-url.com
VITE_ENV=production
```

**5. Custom Domain:**
- Go to Vercel Dashboard → Settings → Domains
- Add your custom domain
- Update DNS records as instructed

---

### Option 2: Netlify

**1. Install Netlify CLI:**
```bash
npm install -g netlify-cli
```

**2. Deploy:**
```bash
cd frontend
netlify deploy --prod
```

**3. Configuration (`netlify.toml`):**
```toml
[build]
  command = "npm run build"
  publish = "dist"

[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200

[build.environment]
  NODE_VERSION = "18"
```

**4. Environment Variables:**
Add in Netlify Dashboard → Site Settings → Environment Variables

---

## 🔧 Backend Deployment

### Option 1: Railway (Recommended for Backend)

**1. Install Railway CLI:**
```bash
npm install -g @railway/cli
```

**2. Login and Init:**
```bash
railway login
cd backend
railway init
```

**3. Add PostgreSQL:**
```bash
railway add postgresql
```

**4. Configure Environment Variables:**
```bash
railway variables set OPENAI_API_KEY=your-key
railway variables set ANTHROPIC_API_KEY=your-key
railway variables set PERPLEXITY_API_KEY=your-key
railway variables set RESEND_API_KEY=your-key
railway variables set DATABASE_URL=${{POSTGRES_URL}}
railway variables set ENVIRONMENT=production
```

**5. Deploy:**
```bash
railway up
```

**6. Configure Start Command:**
In Railway Dashboard:
- Start Command: `uvicorn api.main:app --host 0.0.0.0 --port $PORT`

---

### Option 2: Render

**1. Create `render.yaml`:**
```yaml
services:
  - type: web
    name: geo-scanner-backend
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn api.main:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: PYTHON_VERSION
        value: 3.11
      - key: OPENAI_API_KEY
        sync: false
      - key: ANTHROPIC_API_KEY
        sync: false
      - key: PERPLEXITY_API_KEY
        sync: false
      - key: RESEND_API_KEY
        sync: false
      - key: DATABASE_URL
        fromDatabase:
          name: geo-scanner-db
          property: connectionString
      - key: ENVIRONMENT
        value: production

databases:
  - name: geo-scanner-db
    databaseName: geo_scanner
    user: geo_user
```

**2. Deploy:**
- Connect GitHub repository
- Render auto-detects render.yaml
- Add environment variables in dashboard
- Deploy automatically

---

### Option 3: Fly.io

**1. Install Fly CLI:**
```bash
curl -L https://fly.io/install.sh | sh
```

**2. Login:**
```bash
fly auth login
```

**3. Create `Dockerfile`:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

**4. Create `fly.toml`:**
```toml
app = "geo-scanner"

[build]
  dockerfile = "Dockerfile"

[[services]]
  internal_port = 8080
  protocol = "tcp"

  [[services.ports]]
    port = 80
    handlers = ["http"]

  [[services.ports]]
    port = 443
    handlers = ["tls", "http"]

[env]
  ENVIRONMENT = "production"
```

**5. Deploy:**
```bash
fly launch
fly secrets set OPENAI_API_KEY=your-key
fly secrets set ANTHROPIC_API_KEY=your-key
fly deploy
```

---

## 🗄️ Database Setup

### PostgreSQL on Railway

**1. Add PostgreSQL:**
```bash
railway add postgresql
```

**2. Get Connection String:**
```bash
railway variables get DATABASE_URL
```

**3. Update Backend .env:**
```
DATABASE_URL=postgresql+asyncpg://user:pass@host:port/dbname
```

**4. Run Migrations:**
```bash
python init_db.py
```

---

### PostgreSQL on Render

**1. Create Database:**
- Render Dashboard → New → PostgreSQL
- Name: geo-scanner-db
- Copy connection string

**2. Update Environment:**
```
DATABASE_URL=postgresql+asyncpg://...
```

**3. Run Migrations:**
Connect via SSH or use database migrations

---

### PostgreSQL on Heroku

**1. Add PostgreSQL:**
```bash
heroku addons:create heroku-postgresql:mini
```

**2. Get Connection String:**
```bash
heroku config:get DATABASE_URL
```

**3. Update for AsyncPG:**
Replace `postgresql://` with `postgresql+asyncpg://`

---

## 🔐 Environment Variables

### Backend (.env for production):

```bash
# API Keys
OPENAI_API_KEY=sk-proj-...
ANTHROPIC_API_KEY=sk-ant-api03-...
PERPLEXITY_API_KEY=pplx-...
RESEND_API_KEY=re_...

# Database (PostgreSQL for production)
DATABASE_URL=postgresql+asyncpg://user:pass@host:port/dbname

# CORS (your frontend domains)
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com

# Environment
ENVIRONMENT=production
FRONTEND_URL=https://yourdomain.com
BACKEND_URL=https://api.yourdomain.com

# Email
EMAIL_FROM=reports@yourdomain.com

# Rate Limiting
RATE_LIMIT_PER_MINUTE=10

# Logging
LOG_LEVEL=INFO
```

### Frontend (.env for production):

```bash
VITE_API_URL=https://api.yourdomain.com
VITE_ENV=production
```

---

## 🔧 Post-Deployment Steps

### 1. Initialize Database

```bash
# SSH into backend server
python init_db.py
```

### 2. Test Endpoints

```bash
# Health check
curl https://api.yourdomain.com/health

# Version
curl https://api.yourdomain.com/version

# API docs
open https://api.yourdomain.com/docs
```

### 3. Update CORS

Update CORS_ORIGINS in backend to include your production frontend URL

### 4. Test Complete Flow

1. Visit your frontend URL
2. Start a scan
3. Monitor backend logs
4. Verify email delivery
5. Check PDF report

---

## 📊 Monitoring

### Backend Monitoring

**Railway:**
- Logs: Railway Dashboard → Deployments → Logs
- Metrics: Built-in CPU/memory graphs

**Render:**
- Logs: Render Dashboard → Logs tab
- Metrics: Built-in monitoring

**Fly.io:**
```bash
fly logs
fly status
```

### Frontend Monitoring

**Vercel:**
- Analytics: Built-in Web Analytics
- Logs: Vercel Dashboard → Deployments → Logs

**Netlify:**
- Analytics: Netlify Analytics (paid)
- Logs: Netlify Dashboard → Deploys → Logs

---

## 🚨 Troubleshooting

### Frontend Issues

**Build fails:**
```bash
# Clear cache and rebuild
rm -rf node_modules dist
npm install
npm run build
```

**API calls fail:**
- Check VITE_API_URL is set correctly
- Verify CORS is configured on backend
- Check network tab in browser devtools

### Backend Issues

**Database connection fails:**
- Verify DATABASE_URL format
- Check PostgreSQL is running
- Test connection manually

**API keys not working:**
- Verify environment variables are set
- Check key format (starts with sk-, pplx-, re_)
- Test keys with simple API call

**Rate limiting issues:**
- Check Redis/cache configuration
- Verify rate limiter is working
- Adjust limits if needed

---

## 🎯 Performance Optimization

### Frontend

1. **Enable Compression:**
   - Vercel/Netlify enable gzip automatically
   
2. **CDN:**
   - Both platforms use global CDN
   - Static assets cached at edge

3. **Image Optimization:**
   - Use WebP format
   - Lazy load images
   - Responsive images

### Backend

1. **Connection Pooling:**
   - SQLAlchemy handles automatically
   - Adjust pool size for load

2. **Caching:**
   - AI response cache (1 hour TTL)
   - Consider Redis for distributed cache

3. **Rate Limiting:**
   - 10 scans per email per day
   - Adjust based on usage

---

## 🔒 Security Checklist

- [ ] HTTPS enabled (automatic on all platforms)
- [ ] Environment variables set (not in code)
- [ ] CORS configured for production domains only
- [ ] Rate limiting enabled
- [ ] Security headers active
- [ ] Input sanitization implemented
- [ ] SQL injection prevention (parameterized queries)
- [ ] API keys rotated regularly
- [ ] Database backups enabled
- [ ] Monitoring and alerts set up

---

## 📈 Scaling

### When to Scale

- Response time > 1s
- Error rate > 1%
- CPU > 80%
- Memory > 80%

### How to Scale

**Railway:**
```bash
railway scale --instances 2
```

**Render:**
- Upgrade plan for more resources
- Enable autoscaling

**Fly.io:**
```bash
fly scale count 2
fly scale vm shared-cpu-2x
```

---

## 💰 Cost Estimates

### Free Tier (Testing)
- **Vercel:** Free for personal projects
- **Railway:** $5/month with $5 free credit
- **PostgreSQL:** Included with Railway

### Production
- **Vercel Pro:** $20/month (team features)
- **Railway:** ~$20-50/month (based on usage)
- **Database:** ~$10-20/month
- **Total:** ~$50-90/month

### At Scale (1000+ users)
- **Frontend:** ~$100/month
- **Backend:** ~$200-500/month
- **Database:** ~$100/month
- **Total:** ~$400-700/month

---

## 🎉 Launch Checklist

- [ ] Frontend deployed to Vercel/Netlify
- [ ] Backend deployed to Railway/Render
- [ ] PostgreSQL database set up
- [ ] All environment variables configured
- [ ] Database migrations run
- [ ] CORS configured correctly
- [ ] Custom domain(s) configured
- [ ] SSL certificates active (automatic)
- [ ] Health checks passing
- [ ] Test scan completed successfully
- [ ] Email delivery working
- [ ] PDF generation working
- [ ] Monitoring enabled
- [ ] Error tracking active
- [ ] Backup strategy in place

---

**Your GEO Scanner is ready for production! 🚀**


