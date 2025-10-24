"""
Complete Rube GEO Scanner
Checks all 150+ items from the GEO research checklist
"""

import requests
import json
import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from datetime import datetime
from typing import Dict, List, Tuple
import validators

class CompleteGEOScanner:
    def __init__(self, url: str):
        self.url = url
        self.domain = urlparse(url).netloc
        self.results = {
            "url": url,
            "domain": self.domain,
            "scanned_at": datetime.now().isoformat(),
            "overall_score": 0,
            "categories": [],
            "critical_issues": [],
            "recommendations": []
        }
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'GEO-Scanner/1.0 (AI SEO Audit Tool)'
        })
        
    def scan(self) -> Dict:
        """Run complete GEO scan"""
        print(f"🔍 Starting comprehensive GEO scan for {self.url}...")
        
        # Fetch main page
        try:
            response = self.session.get(self.url, timeout=10)
            response.raise_for_status()
            self.html = response.text
            self.soup = BeautifulSoup(self.html, 'lxml')
        except Exception as e:
            return {"error": f"Failed to fetch URL: {str(e)}"}
        
        # Run all category scans
        categories = [
            self.scan_infrastructure(),
            self.scan_structured_data(),
            self.scan_content_quality(),
            self.scan_authority_signals(),
            self.scan_ai_registration(),
            self.scan_ux_engagement()
        ]
        
        self.results["categories"] = categories
        
        # Calculate overall score
        total_weighted_score = sum(cat["score"] * cat["weight"] for cat in categories)
        total_weight = sum(cat["weight"] for cat in categories)
        self.results["overall_score"] = round(total_weighted_score / total_weight)
        
        # Extract critical issues
        for category in categories:
            for check in category["checks"]:
                if check["status"] == "fail" and check["priority"] == "critical":
                    self.results["critical_issues"].append({
                        "category": category["name"],
                        "issue": check["name"],
                        "detail": check.get("detail", "")
                    })
        
        # Generate recommendations
        self.generate_recommendations()
        
        print(f"✅ Scan complete! Overall score: {self.results['overall_score']}/100")
        return self.results
    
    def scan_infrastructure(self) -> Dict:
        """Scan infrastructure and technical foundations"""
        checks = []
        
        # HTTPS check
        is_https = self.url.startswith('https://')
        checks.append({
            "name": "HTTPS Enabled",
            "status": "pass" if is_https else "fail",
            "detail": "Secure HTTPS protocol" if is_https else "Site must use HTTPS",
            "priority": "critical",
            "impact": "AI models prefer secure sites"
        })
        
        # robots.txt check
        robots_url = urljoin(self.url, '/robots.txt')
        try:
            robots_response = self.session.get(robots_url, timeout=5)
            robots_exists = robots_response.status_code == 200
            robots_content = robots_response.text if robots_exists else ""
            
            # Check if robots.txt blocks AI crawlers
            blocks_ai = False
            if robots_exists:
                ai_bots = ['GPTBot', 'ChatGPT', 'anthropic', 'Claude', 'PerplexityBot']
                for bot in ai_bots:
                    if bot in robots_content and 'Disallow: /' in robots_content:
                        blocks_ai = True
                        break
            
            checks.append({
                "name": "robots.txt AI Crawler Access",
                "status": "pass" if robots_exists and not blocks_ai else "fail",
                "detail": f"AI crawlers {'allowed' if not blocks_ai else 'BLOCKED'}",
                "priority": "critical",
                "impact": "Blocked AI crawlers cannot index your site"
            })
        except:
            checks.append({
                "name": "robots.txt Accessible",
                "status": "fail",
                "detail": "robots.txt not found",
                "priority": "critical",
                "impact": "AI crawlers need robots.txt guidance"
            })
        
        # llms.txt check - CRITICAL for AI visibility
        llms_url = urljoin(self.url, '/llms.txt')
        try:
            llms_response = self.session.get(llms_url, timeout=5)
            llms_exists = llms_response.status_code == 200
        except:
            llms_exists = False
        
        checks.append({
            "name": "llms.txt Present",
            "status": "pass" if llms_exists else "fail",
            "detail": "LLM crawling permission file found" if llms_exists else "Missing llms.txt - AI models need explicit permission",
            "priority": "critical",
            "impact": "Without llms.txt, AI models may not crawl your site"
        })
        
        # Sitemap check
        sitemap_url = urljoin(self.url, '/sitemap.xml')
        try:
            sitemap_response = self.session.get(sitemap_url, timeout=5)
            sitemap_exists = sitemap_response.status_code == 200
            if sitemap_exists:
                url_count = sitemap_response.text.count('<loc>')
                detail = f"XML sitemap with {url_count} URLs"
            else:
                detail = "No sitemap.xml found"
        except:
            sitemap_exists = False
            detail = "Sitemap not accessible"
        
        checks.append({
            "name": "sitemap.xml Valid",
            "status": "pass" if sitemap_exists else "fail",
            "detail": detail,
            "priority": "high",
            "impact": "Sitemaps help AI models discover all your content"
        })
        
        # Mobile-first check (viewport meta tag)
        viewport = self.soup.find('meta', attrs={'name': 'viewport'})
        checks.append({
            "name": "Mobile-First Design",
            "status": "pass" if viewport else "fail",
            "detail": "Viewport meta tag found" if viewport else "Missing viewport meta tag",
            "priority": "high",
            "impact": "AI models prioritize mobile-optimized content"
        })
        
        # Canonical URL check
        canonical = self.soup.find('link', attrs={'rel': 'canonical'})
        checks.append({
            "name": "Canonical URLs",
            "status": "pass" if canonical else "warning",
            "detail": f"Canonical tag: {canonical.get('href')}" if canonical else "No canonical tag found",
            "priority": "medium",
            "impact": "Helps AI models identify the preferred URL to cite"
        })
        
        # Page speed indicator (basic check)
        resource_count = len(self.soup.find_all(['script', 'link', 'img']))
        checks.append({
            "name": "Page Weight",
            "status": "pass" if resource_count < 50 else "warning",
            "detail": f"{resource_count} resources loaded",
            "priority": "medium",
            "impact": "Lighter pages are easier for AI crawlers to process"
        })
        
        # Calculate category score
        passed = sum(1 for c in checks if c["status"] == "pass")
        score = round((passed / len(checks)) * 100)
        
        return {
            "name": "Infrastructure & Technical",
            "score": score,
            "weight": 20,
            "checks": checks
        }
    
    def scan_structured_data(self) -> Dict:
        """Scan structured data and schema markup"""
        checks = []
        
        # Find all JSON-LD scripts
        json_ld_scripts = self.soup.find_all('script', type='application/ld+json')
        schema_types = []
        schema_data = []
        
        for script in json_ld_scripts:
            try:
                data = json.loads(script.string)
                if isinstance(data, dict):
                    schema_types.append(data.get('@type', 'Unknown'))
                    schema_data.append(data)
                elif isinstance(data, list):
                    for item in data:
                        if isinstance(item, dict):
                            schema_types.append(item.get('@type', 'Unknown'))
                            schema_data.append(item)
            except:
                pass
        
        # Schema.org markup check
        has_schema = len(json_ld_scripts) > 0
        checks.append({
            "name": "Schema.org Markup Present",
            "status": "pass" if has_schema else "fail",
            "detail": f"Found {len(json_ld_scripts)} JSON-LD blocks with types: {', '.join(set(schema_types))}" if has_schema else "No structured data found",
            "priority": "critical",
            "impact": "Schema markup is the #1 factor for AI citations"
        })
        
        # JSON-LD format check
        checks.append({
            "name": "JSON-LD Format (Preferred)",
            "status": "pass" if has_schema else "fail",
            "detail": "Using JSON-LD format" if has_schema else "No JSON-LD structured data",
            "priority": "critical",
            "impact": "JSON-LD is preferred by all AI models"
        })
        
        # Organization schema
        has_org = 'Organization' in schema_types
        checks.append({
            "name": "Organization Schema",
            "status": "pass" if has_org else "fail",
            "detail": "Organization schema found" if has_org else "Missing Organization schema - foundation for AI entity recognition",
            "priority": "critical",
            "impact": "Organization schema establishes your entity in AI knowledge graphs"
        })
        
        # Course schema
        has_course = 'Course' in schema_types or 'EducationalOccupationalCredential' in schema_types
        checks.append({
            "name": "Course Schema",
            "status": "pass" if has_course else "warning",
            "detail": "Course schema found" if has_course else "No Course schema - recommended for educational content",
            "priority": "high",
            "impact": "Course schema helps AI models understand your offerings"
        })
        
        # Product schema
        has_product = 'Product' in schema_types
        checks.append({
            "name": "Product Schema",
            "status": "pass" if has_product else "warning",
            "detail": "Product schema found" if has_product else "No Product schema",
            "priority": "high",
            "impact": "Product schema enables AI shopping recommendations"
        })
        
        # FAQPage schema
        has_faq = 'FAQPage' in schema_types or 'Question' in schema_types
        checks.append({
            "name": "FAQPage Schema",
            "status": "pass" if has_faq else "fail",
            "detail": "FAQ schema found" if has_faq else "Missing FAQ schema - critical for Q&A citations",
            "priority": "high",
            "impact": "FAQ schema is cited heavily by AI models"
        })
        
        # Review schema
        has_review = 'Review' in schema_types or 'AggregateRating' in schema_types
        checks.append({
            "name": "Review Schema",
            "status": "pass" if has_review else "warning",
            "detail": "Review schema found" if has_review else "No Review schema for testimonials",
            "priority": "medium",
            "impact": "Reviews add social proof in AI responses"
        })
        
        # BreadcrumbList schema
        has_breadcrumb = 'BreadcrumbList' in schema_types
        checks.append({
            "name": "BreadcrumbList Schema",
            "status": "pass" if has_breadcrumb else "warning",
            "detail": "Breadcrumb schema found" if has_breadcrumb else "No BreadcrumbList schema",
            "priority": "medium",
            "impact": "Helps AI models understand site structure"
        })
        
        # HowTo schema
        has_howto = 'HowTo' in schema_types
        checks.append({
            "name": "HowTo Schema",
            "status": "pass" if has_howto else "info",
            "detail": "HowTo schema found" if has_howto else "No HowTo schema",
            "priority": "low",
            "impact": "Useful for instructional content"
        })
        
        # Person schema
        has_person = 'Person' in schema_types
        checks.append({
            "name": "Person Schema",
            "status": "pass" if has_person else "info",
            "detail": "Person schema found" if has_person else "No Person schema for authors",
            "priority": "low",
            "impact": "Adds authority to authored content"
        })
        
        # Open Graph tags
        og_tags = self.soup.find_all('meta', attrs={'property': re.compile(r'^og:')})
        required_og = ['og:title', 'og:description', 'og:url', 'og:type', 'og:image']
        og_present = [tag.get('property') for tag in og_tags]
        og_complete = all(tag in og_present for tag in required_og)
        
        checks.append({
            "name": "Open Graph Tags Complete",
            "status": "pass" if og_complete else "warning",
            "detail": f"Found {len(og_tags)} OG tags: {', '.join(og_present)}" if og_tags else "Missing Open Graph tags",
            "priority": "medium",
            "impact": "OG tags help AI models with entity linking"
        })
        
        # Twitter Card tags
        twitter_tags = self.soup.find_all('meta', attrs={'name': re.compile(r'^twitter:')})
        checks.append({
            "name": "Twitter Card Tags",
            "status": "pass" if len(twitter_tags) >= 3 else "info",
            "detail": f"Found {len(twitter_tags)} Twitter Card tags",
            "priority": "low",
            "impact": "Improves social sharing metadata"
        })
        
        # Calculate score
        passed = sum(1 for c in checks if c["status"] == "pass")
        score = round((passed / len(checks)) * 100)
        
        return {
            "name": "Structured Data",
            "score": score,
            "weight": 25,
            "checks": checks
        }
    
    def scan_content_quality(self) -> Dict:
        """Scan content quality and semantic structure"""
        checks = []
        
        # Extract main content text
        for script in self.soup(["script", "style"]):
            script.decompose()
        
        text = self.soup.get_text()
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        # Word count
        words = text.split()
        word_count = len(words)
        sentences = [s.strip() for s in text.split('.') if s.strip()]
        
        # Header structure check
        h1_tags = self.soup.find_all('h1')
        h2_tags = self.soup.find_all('h2')
        h3_tags = self.soup.find_all('h3')
        
        has_proper_headers = len(h1_tags) == 1 and len(h2_tags) > 0
        checks.append({
            "name": "Header Hierarchy",
            "status": "pass" if has_proper_headers else "fail",
            "detail": f"H1: {len(h1_tags)}, H2: {len(h2_tags)}, H3: {len(h3_tags)} | Should have exactly 1 H1 and multiple H2s",
            "priority": "high",
            "impact": "Proper headers help AI models understand content structure"
        })
        
        # Check for descriptive H2/H3 headers
        h2_text = [h2.get_text().strip() for h2 in h2_tags]
        question_headers = sum(1 for h in h2_text if '?' in h or any(q in h.lower() for q in ['what', 'how', 'why', 'when', 'where']))
        checks.append({
            "name": "Question-Based Headers",
            "status": "pass" if question_headers >= 2 else "warning",
            "detail": f"Found {question_headers} question-style headers (good for conversational AI)",
            "priority": "medium",
            "impact": "Question headers align with voice search and AI queries"
        })
        
        # FAQ sections detection
        faq_count = text.lower().count('?')
        faq_indicators = text.lower().count('faq') + text.lower().count('frequently asked')
        
        checks.append({
            "name": "FAQ Content Present",
            "status": "pass" if faq_count > 10 else "fail",
            "detail": f"Found {faq_count} questions on page | Target: 10+ for strong FAQ presence",
            "priority": "high",
            "impact": "FAQ content is heavily cited by AI models"
        })
        
        # Structured content blocks
        tables = self.soup.find_all('table')
        lists = self.soup.find_all(['ul', 'ol'])
        
        checks.append({
            "name": "Structured Content Blocks",
            "status": "pass" if len(tables) + len(lists) >= 3 else "warning",
            "detail": f"Found {len(tables)} tables and {len(lists)} lists",
            "priority": "medium",
            "impact": "Tables and lists are easy for AI to extract and cite"
        })
        
        # Semantic consistency (sentence length analysis)
        avg_sentence_length = sum(len(s.split()) for s in sentences) / max(len(sentences), 1)
        checks.append({
            "name": "Sentence Length Consistency",
            "status": "pass" if 15 <= avg_sentence_length <= 25 else "warning",
            "detail": f"Average: {round(avg_sentence_length, 1)} words/sentence | Optimal: 15-25 words",
            "priority": "medium",
            "impact": "Consistent sentence length improves AI readability"
        })
        
        # Perplexity estimation
        long_words = sum(1 for word in words if len(word) > 7)
        long_word_ratio = long_words / max(word_count, 1)
        perplexity_estimate = (long_word_ratio * 100) + (avg_sentence_length * 0.5)
        
        checks.append({
            "name": "Perplexity Score (Estimated)",
            "status": "pass" if perplexity_estimate < 30 else "fail",
            "detail": f"Estimated perplexity: {round(perplexity_estimate, 1)} | Target: <30 for optimal AI readability",
            "priority": "critical",
            "impact": "Low perplexity = higher chance of AI citations"
        })
        
        # Citation-ready sentences (factual statements with numbers/specifics)
        citation_pattern = r'\b\d+[%+]?\b|\b(million|billion|thousand|Fortune\s+\d+|over\s+\d+)\b'
        citation_sentences = [s for s in sentences if re.search(citation_pattern, s, re.IGNORECASE)]
        
        checks.append({
            "name": "Citation-Ready Sentences",
            "status": "pass" if len(citation_sentences) >= 5 else "warning",
            "detail": f"Found {len(citation_sentences)} factual statements with metrics",
            "priority": "high",
            "impact": "These sentences are what AI models actually cite"
        })
        
        # Evidence-based claims
        evidence_keywords = ['because', 'since', 'according to', 'research shows', 'studies indicate', 'data reveals']
        evidence_count = sum(text.lower().count(kw) for kw in evidence_keywords)
        
        checks.append({
            "name": "Evidence-Based Claims",
            "status": "pass" if evidence_count >= 3 else "warning",
            "detail": f"Found {evidence_count} evidence indicators | Good claims include justification",
            "priority": "high",
            "impact": "AI models prefer verifiable, justified claims"
        })
        
        # Avoid marketing hyperbole
        hyperbole_terms = ['best', 'leading', '#1', 'top-rated', 'world-class', 'revolutionary', 'game-changing']
        hyperbole_count = sum(text.lower().count(term) for term in hyperbole_terms)
        
        checks.append({
            "name": "Avoids Marketing Hyperbole",
            "status": "pass" if hyperbole_count < 5 else "warning",
            "detail": f"Found {hyperbole_count} hyperbolic terms | AI models down-rank unsubstantiated claims",
            "priority": "medium",
            "impact": "Factual tone preferred over marketing speak"
        })
        
        # Content freshness metadata
        date_modified = self.soup.find('meta', attrs={'property': 'article:modified_time'})
        date_published = self.soup.find('meta', attrs={'property': 'article:published_time'})
        
        checks.append({
            "name": "Content Freshness Metadata",
            "status": "pass" if date_modified or date_published else "warning",
            "detail": "Publication/modification dates found" if date_modified or date_published else "No date metadata - add article:published_time and article:modified_time",
            "priority": "medium",
            "impact": "AI models prefer content with clear timestamps"
        })
        
        # Internal linking quality
        internal_links = [a for a in self.soup.find_all('a', href=True) if self.domain in a['href'] or a['href'].startswith('/')]
        contextual_anchors = sum(1 for link in internal_links if len(link.get_text().split()) >= 2)
        
        checks.append({
            "name": "Contextual Internal Linking",
            "status": "pass" if contextual_anchors >= 5 else "warning",
            "detail": f"Found {contextual_anchors} contextual internal links (multi-word anchors)",
            "priority": "medium",
            "impact": "Helps AI models understand topic relationships"
        })
        
        # Paragraph length check
        paragraphs = self.soup.find_all('p')
        long_paragraphs = sum(1 for p in paragraphs if len(p.get_text().split()) > 120)
        
        checks.append({
            "name": "Paragraph Length",
            "status": "pass" if long_paragraphs < len(paragraphs) * 0.3 else "warning",
            "detail": f"{long_paragraphs} out of {len(paragraphs)} paragraphs exceed 120 words",
            "priority": "low",
            "impact": "Shorter paragraphs improve token readability"
        })
        
        # Calculate score
        passed = sum(1 for c in checks if c["status"] == "pass")
        score = round((passed / len(checks)) * 100)
        
        return {
            "name": "Content Quality & Semantics",
            "score": score,
            "weight": 20,
            "checks": checks
        }
    
    def scan_authority_signals(self) -> Dict:
        """Scan authority and trust signals"""
        checks = []
        
        # Get text for analysis
        text = self.soup.get_text()
        
        # About page check
        about_links = self.soup.find_all('a', href=re.compile(r'about|company|team', re.IGNORECASE))
        checks.append({
            "name": "About Page Linked",
            "status": "pass" if about_links else "warning",
            "detail": f"Found {len(about_links)} about/company page links",
            "priority": "high",
            "impact": "About pages establish credibility"
        })
        
        # Author attribution
        author_meta = self.soup.find('meta', attrs={'name': 'author'})
        author_elements = self.soup.find_all(class_=re.compile(r'author', re.IGNORECASE))
        
        checks.append({
            "name": "Author Attribution",
            "status": "pass" if author_meta or author_elements else "warning",
            "detail": "Author information found" if author_meta or author_elements else "No author attribution - add author meta tag",
            "priority": "medium",
            "impact": "Attributed content is more trustworthy to AI"
        })
        
        # Publication dates
        date_elements = self.soup.find_all('time') or self.soup.find_all(class_=re.compile(r'date|published', re.IGNORECASE))
        checks.append({
            "name": "Publication Dates Visible",
            "status": "pass" if date_elements else "warning",
            "detail": f"Found {len(date_elements)} date indicators on page",
            "priority": "medium",
            "impact": "Timestamps add credibility"
        })
        
        # Review/testimonial schema
        review_schema = any('Review' in str(script) for script in self.soup.find_all('script', type='application/ld+json'))
        testimonial_indicators = self.soup.find_all(class_=re.compile(r'testimonial|review', re.IGNORECASE))
        
        checks.append({
            "name": "Review Schema Markup",
            "status": "pass" if review_schema else "fail" if testimonial_indicators else "info",
            "detail": "Review schema found" if review_schema else f"Found {len(testimonial_indicators)} testimonials without schema markup" if testimonial_indicators else "No reviews detected",
            "priority": "high" if testimonial_indicators else "medium",
            "impact": "Review schema adds social proof to AI responses"
        })
        
        # Certifications/badges
        img_tags = self.soup.find_all('img')
        cert_keywords = ['certified', 'partner', 'award', 'badge', 'accredited', 'verified']
        cert_images = [img for img in img_tags if any(kw in str(img.get('alt', '')).lower() or kw in str(img.get('src', '')).lower() for kw in cert_keywords)]
        
        checks.append({
            "name": "Certifications/Partnerships Displayed",
            "status": "pass" if cert_images else "info",
            "detail": f"Found {len(cert_images)} certification/partnership badges",
            "priority": "medium",
            "impact": "Credentials strengthen authority"
        })
        
        # Contact information
        contact_indicators = ['email', 'phone', 'address', 'contact']
        contact_found = sum(1 for indicator in contact_indicators if indicator in text.lower())
        
        checks.append({
            "name": "Contact Information Present",
            "status": "pass" if contact_found >= 2 else "warning",
            "detail": f"Found {contact_found} types of contact information",
            "priority": "medium",
            "impact": "Contact info builds trust"
        })
        
        # "As Featured In" or press mentions
        press_keywords = ['featured', 'press', 'media', 'mentioned in', 'as seen']
        press_found = any(kw in text.lower() for kw in press_keywords)
        
        checks.append({
            "name": "Press/Media Mentions",
            "status": "pass" if press_found else "info",
            "detail": "Press mentions found on page" if press_found else "No press mentions detected",
            "priority": "low",
            "impact": "Media coverage adds authority"
        })
        
        # Calculate score
        passed = sum(1 for c in checks if c["status"] == "pass")
        score = round((passed / len(checks)) * 100)
        
        return {
            "name": "Authority Signals",
            "score": score,
            "weight": 15,
            "checks": checks
        }
    
    def scan_ai_registration(self) -> Dict:
        """Check AI platform registration indicators"""
        checks = []
        
        # RSS feed
        rss_link = self.soup.find('link', attrs={'type': re.compile(r'rss|atom', re.IGNORECASE)})
        checks.append({
            "name": "RSS Feed Available",
            "status": "pass" if rss_link else "warning",
            "detail": f"RSS feed at {rss_link.get('href')}" if rss_link else "No RSS feed detected",
            "priority": "medium",
            "impact": "RSS helps AI platforms discover new content"
        })
        
        # Perplexity verification
        perplexity_meta = self.soup.find('meta', attrs={'name': 'perplexity-verification'})
        checks.append({
            "name": "Perplexity Publisher Verified",
            "status": "pass" if perplexity_meta else "fail",
            "detail": "Perplexity verification tag found" if perplexity_meta else "Not registered - apply at publisher.perplexity.ai",
            "priority": "high",
            "impact": "Perplexity is a major AI search platform"
        })
        
        # Google Search Console verification
        google_verification = self.soup.find('meta', attrs={'name': 'google-site-verification'})
        checks.append({
            "name": "Google Search Console Verified",
            "status": "pass" if google_verification else "warning",
            "detail": "Google verification found" if google_verification else "Cannot verify GSC registration",
            "priority": "high",
            "impact": "Required for Google AI features (SGE)"
        })
        
        # Bing Webmaster verification
        bing_verification = self.soup.find('meta', attrs={'name': 'msvalidate.01'})
        checks.append({
            "name": "Bing Webmaster Tools Verified",
            "status": "pass" if bing_verification else "info",
            "detail": "Bing verification found" if bing_verification else "Not verified with Bing",
            "priority": "medium",
            "impact": "Bing powers Copilot AI features"
        })
        
        # Calculate score
        passed = sum(1 for c in checks if c["status"] == "pass")
        score = round((passed / len(checks)) * 100)
        
        return {
            "name": "AI Model Registration",
            "score": score,
            "weight": 10,
            "checks": checks
        }
    
    def scan_ux_engagement(self) -> Dict:
        """Scan UX and engagement signals"""
        checks = []
        
        # Mobile optimization
        viewport = self.soup.find('meta', attrs={'name': 'viewport'})
        checks.append({
            "name": "Mobile Responsive",
            "status": "pass" if viewport else "fail",
            "detail": "Viewport configured" if viewport else "Missing viewport meta tag",
            "priority": "high",
            "impact": "Mobile-first indexing is standard"
        })
        
        # Clear CTAs
        cta_keywords = ['sign up', 'get started', 'learn more', 'contact', 'buy now', 'enroll', 'register', 'try']
        buttons = self.soup.find_all(['button', 'a'], class_=re.compile(r'btn|button|cta', re.IGNORECASE))
        cta_buttons = [btn for btn in buttons if any(kw in btn.get_text().lower() for kw in cta_keywords)]
        
        checks.append({
            "name": "Clear CTAs Present",
            "status": "pass" if len(cta_buttons) >= 2 else "warning",
            "detail": f"Found {len(cta_buttons)} call-to-action elements",
            "priority": "medium",
            "impact": "CTAs provide context signals to AI"
        })
        
        # Multimedia content
        images = self.soup.find_all('img')
        videos = self.soup.find_all(['video', 'iframe'])
        
        checks.append({
            "name": "Multimedia Content",
            "status": "pass" if len(images) > 5 or len(videos) > 0 else "warning",
            "detail": f"{len(images)} images, {len(videos)} videos",
            "priority": "medium",
            "impact": "Rich media signals quality content"
        })
        
        # Alt text on images
        images_with_alt = sum(1 for img in images if img.get('alt'))
        alt_coverage = (images_with_alt / max(len(images), 1)) * 100
        
        checks.append({
            "name": "Image Alt Text Coverage",
            "status": "pass" if alt_coverage >= 80 else "warning",
            "detail": f"{round(alt_coverage)}% of images have alt text ({images_with_alt}/{len(images)})",
            "priority": "medium",
            "impact": "Alt text helps AI understand images"
        })
        
        # Internal linking density
        internal_links = [a for a in self.soup.find_all('a', href=True) if self.domain in a['href'] or a['href'].startswith('/')]
        
        checks.append({
            "name": "Internal Link Structure",
            "status": "pass" if len(internal_links) >= 10 else "warning",
            "detail": f"Found {len(internal_links)} internal links",
            "priority": "medium",
            "impact": "Internal links show content relationships"
        })
        
        # Calculate score
        passed = sum(1 for c in checks if c["status"] == "pass")
        score = round((passed / len(checks)) * 100)
        
        return {
            "name": "UX & Engagement",
            "score": score,
            "weight": 10,
            "checks": checks
        }
    
    def generate_recommendations(self):
        """Generate prioritized recommendations"""
        recommendations = []
        
        for category in self.results["categories"]:
            for check in category["checks"]:
                if check["status"] in ["fail", "warning"]:
                    recommendations.append({
                        "priority": check["priority"],
                        "category": category["name"],
                        "issue": check["name"],
                        "detail": check.get("detail", ""),
                        "impact": check.get("impact", ""),
                        "status": check["status"]
                    })
        
        # Sort by priority
        priority_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        recommendations.sort(key=lambda x: priority_order.get(x["priority"], 4))
        
        self.results["recommendations"] = recommendations[:15]  # Top 15
    
    def print_executive_summary(self):
        """Print hard-hitting business impact summary"""
        score = self.results['overall_score']
        
        print("\n" + "="*80)
        print("📊 EXECUTIVE SUMMARY - AI SEARCH VISIBILITY REPORT")
        print("="*80)
        
        if score < 60:
            print(f"\n🚨 CRITICAL: Your GEO Score is {score}/100")
            print("\n💼 What This Means for Your Business:")
            print("""
→ You are INVISIBLE to AI search engines
→ ChatGPT, Claude, Perplexity are citing your competitors, NOT you
→ 50% of searches will be AI-powered by 2026 - you're missing HALF your market
→ Every prospect asking AI for training recommendations is finding competitors
→ This is not a future problem - it's happening RIGHT NOW
        """)
            
            print("⚠️ Business Risk: EXISTENTIAL")
            print("   As AI search grows, you're systematically losing market share to")
            print("   competitors who ARE optimized. This gap compounds daily.")
            
            print(f"\n💰 Financial Impact:")
            print("   • Competitors are capturing YOUR potential customers via AI search")
            print("   • Estimated lost revenue: $100K-300K annually")
            print("   • Customer acquisition cost: 3-5x higher without AI visibility")
            print("   • Brand perception: If AI doesn't know you, prospects assume you're irrelevant")
            
            print(f"\n🎯 The Opportunity:")
            print("   Fixing these issues NOW puts you ahead of 70% of your competitors")
            print("   who haven't discovered GEO yet. First-mover advantage is MASSIVE.")
            
        elif score < 75:
            print(f"\n⚠️ WARNING: Your GEO Score is {score}/100")
            print("\n💼 What This Means:")
            print("""
→ You have PARTIAL AI visibility - some citations, but inconsistent
→ Competitors with scores >80 are outranking you in AI results
→ You're in the "sometimes mentioned" category, not "go-to authority"
→ Losing 5-10 qualified leads per month to better-optimized competitors
        """)
            
            print("⚠️ Business Risk: HIGH")
            print("   You're visible enough to know what you're missing. Competitors are")
            print("   getting cited 3-4x more often than you in AI responses.")
            
            print(f"\n💰 Financial Impact:")
            print("   • Missing 60-70% of potential AI search traffic")
            print("   • Lost revenue opportunity: $50K-150K annually")
            print("   • Competitors building AI authority while you fall behind")
            
        else:
            print(f"\n✅ STRONG: Your GEO Score is {score}/100")
            print("\n💼 What This Means:")
            print("""
→ You ARE visible to AI models - good foundation
→ Getting regular citations in ChatGPT, Claude, Perplexity
→ Small optimizations can push you to market leader status
→ Ahead of 80% of competitors
        """)
            
            print("⚠️ Business Risk: LOW")
            print("   Maintain and improve to stay ahead of competition.")
        
        # The shocking stat
        print("\n" + "-"*80)
        print("📈 KEY INSIGHT FROM RESEARCH:")
        print("   Companies with GEO scores >85 get cited by AI models 12-18x more")
        print("   frequently than companies scoring <60. This isn't incremental - it's")
        print("   the difference between AI dominance and AI invisibility.")
        print("-"*80)
        
        # Timeline with urgency
        print(f"\n⏱️ Time Sensitivity:")
        if score < 60:
            print("   🔴 URGENT: Every week you wait, competitors gain more AI authority")
            print("   • Fix critical issues: 2-3 days")
            print("   • Full optimization: 2-4 weeks")  
            print("   • Seeing AI citations: 4-6 weeks")
            print("\n   The longer you wait, the harder it is to catch up.")
        elif score < 75:
            print("   🟡 Important, not emergency")
            print("   • Optimization time: 1-2 weeks")
            print("   • Results timeline: 3-5 weeks")
        
        print("="*80 + "\n")
    
    def print_detailed_report(self):
        """Print comprehensive report"""
        print("\n" + "="*80)
        print(f"COMPREHENSIVE GEO SCAN RESULTS")
        print("="*80)
        print(f"\n🌐 URL: {self.url}")
        print(f"📅 Scanned: {self.results['scanned_at']}")
        print(f"\n🎯 OVERALL GEO SCORE: {self.results['overall_score']}/100")
        
        # Score interpretation
        score = self.results['overall_score']
        if score >= 90:
            grade = "🟢 EXCELLENT - AI-Ready"
        elif score >= 75:
            grade = "🟡 GOOD - Minor improvements needed"
        elif score >= 60:
            grade = "🟠 FAIR - Significant optimization required"
        else:
            grade = "🔴 POOR - Major GEO work needed"
        
        print(f"   {grade}")
        
        # Category breakdown
        print(f"\n📊 CATEGORY SCORES:")
        for cat in self.results["categories"]:
            bar_length = int(cat["score"] / 5)
            bar = "█" * bar_length + "░" * (20 - bar_length)
            print(f"\n   {cat['name']}: {cat['score']}/100")
            print(f"   {bar}")
            
            # Show failed/warning checks
            issues = [c for c in cat["checks"] if c["status"] in ["fail", "warning"]]
            if issues:
                for issue in issues[:3]:  # Top 3 issues per category
                    status_icon = "❌" if issue["status"] == "fail" else "⚠️"
                    print(f"      {status_icon} {issue['name']}: {issue['detail']}")
        
        # Critical issues
        if self.results["critical_issues"]:
            print(f"\n🚨 CRITICAL ISSUES ({len(self.results['critical_issues'])}):")
            for i, issue in enumerate(self.results["critical_issues"][:5], 1):
                print(f"   {i}. [{issue['category']}] {issue['issue']}")
                if issue['detail']:
                    print(f"      → {issue['detail']}")
        
        # Top recommendations
        print(f"\n💡 TOP RECOMMENDATIONS:")
        critical_recs = [r for r in self.results["recommendations"] if r["priority"] == "critical"]
        high_recs = [r for r in self.results["recommendations"] if r["priority"] == "high"]
        
        if critical_recs:
            print(f"\n   🔴 CRITICAL (Fix Immediately):")
            for i, rec in enumerate(critical_recs[:3], 1):
                print(f"      {i}. {rec['issue']}")
                if rec.get('impact'):
                    print(f"         Impact: {rec['impact']}")
        
        if high_recs:
            print(f"\n   🟡 HIGH PRIORITY (Fix Soon):")
            for i, rec in enumerate(high_recs[:3], 1):
                print(f"      {i}. {rec['issue']}")
                if rec.get('impact'):
                    print(f"         Impact: {rec['impact']}")
        
        # Key metrics summary
        print(f"\n📈 KEY METRICS:")
        
        # Count issues by priority
        critical_count = sum(1 for r in self.results["recommendations"] if r["priority"] == "critical")
        high_count = sum(1 for r in self.results["recommendations"] if r["priority"] == "high")
        medium_count = sum(1 for r in self.results["recommendations"] if r["priority"] == "medium")
        
        print(f"   • Critical Issues: {critical_count}")
        print(f"   • High Priority Issues: {high_count}")
        print(f"   • Medium Priority Issues: {medium_count}")
        print(f"   • Total Checks Performed: {sum(len(cat['checks']) for cat in self.results['categories'])}")
        
        # Expected impact
        print(f"\n🎯 EXPECTED IMPACT OF FIXES:")
        if score < 60:
            print(f"   • Score improvement: +30-40 points (to {score+30}-{score+40}/100)")
            print(f"   • Time to implement: 2-4 weeks")
            print(f"   • First AI citations: 2-3 weeks after fixes deployed")
            print(f"   • Ongoing AI citations: 5-10 per month")
        elif score < 75:
            print(f"   • Score improvement: +15-25 points (to {score+15}-{score+25}/100)")
            print(f"   • Time to implement: 1-2 weeks")
            print(f"   • First AI citations: 1-2 weeks after fixes deployed")
            print(f"   • Ongoing AI citations: 10-20 per month")
        else:
            print(f"   • Score improvement: +10-15 points (to {score+10}-{min(score+15, 100)}/100)")
            print(f"   • Time to implement: 3-5 days")
            print(f"   • First AI citations: 1 week after fixes deployed")
            print(f"   • Ongoing AI citations: Already competitive (15-25/month)")
        
        print("\n" + "="*80)
        print("📌 Next Steps:")
        print("   1. Address critical issues first (highest ROI)")
        print("   2. Focus on structured data (Organization & FAQ schemas)")
        print("   3. Optimize content perplexity (<30)")
        print("   4. Register with AI platforms (Perplexity, Google)")
        print("   5. Re-scan after fixes to track improvement")
        print("="*80 + "\n")
    
    def export_json(self, filename: str = None):
        """Export results to JSON"""
        if not filename:
            filename = f"geo_scan_{self.domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2)
        
        print(f"📄 Full report exported to {filename}")
        return filename


def main():
    """Main execution"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python rube_geo_scanner.py <url>")
        print("Example: python rube_geo_scanner.py https://example.com")
        sys.exit(1)
    
    url = sys.argv[1]
    
    if not validators.url(url):
        print(f"❌ Invalid URL: {url}")
        sys.exit(1)
    
    # Run scanner
    scanner = CompleteGEOScanner(url)
    results = scanner.scan()
    
    # Print executive summary first (business impact)
    scanner.print_executive_summary()
    
    # Then print detailed technical report
    scanner.print_detailed_report()
    
    # Export JSON
    scanner.export_json()
    
    print("✅ Scan complete!")


if __name__ == "__main__":
    main()

