import { Search, Sparkles, TrendingUp, Zap, Shield, Target, BarChart3, Users, ArrowRight, CheckCircle, ChevronDown, Brain, Globe, Rocket, Star, Award, TrendingUp as TrendingUpIcon, BarChart, PieChart, Activity, Eye, Search as SearchIcon, Bot, Cpu, Database, Network, Layers, Compass, ArrowUpRight, Play, Download, ExternalLink, Crown } from 'lucide-react'
import { useNavigate } from 'react-router-dom'

export default function LandingPage() {
  const navigate = useNavigate()
  
  const handleStart = () => {
    navigate('/onboarding')
  }
  return (
    <div className="min-h-screen bg-white">
      {/* Top Banner */}
      <div className="bg-purple-600 text-white text-center py-2 text-sm">
        <span>Announcing Axilot's State of AI Search 2025 Report!</span>
        <span className="ml-2 underline cursor-pointer">Report!</span>
      </div>

      {/* Navigation */}
      <nav className="px-6 py-4 border-b">
        <div className="max-w-7xl mx-auto flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 bg-gradient-to-r from-purple-600 to-blue-600 rounded-lg flex items-center justify-center">
              <span className="text-white font-bold text-sm">A</span>
            </div>
            <span className="text-xl font-bold text-gray-900">Axilot</span>
          </div>
          
          <div className="hidden lg:flex items-center gap-8">
            <button className="flex items-center gap-2 text-gray-600 hover:text-gray-900 transition-colors">
              <span>Platform</span>
              <ChevronDown className="w-4 h-4" />
            </button>
            <button className="flex items-center gap-2 text-gray-600 hover:text-gray-900 transition-colors">
              <span>Our Features</span>
              <ChevronDown className="w-4 h-4" />
            </button>
            <button onClick={() => document.getElementById('case-studies')?.scrollIntoView({ behavior: 'smooth' })} className="text-gray-600 hover:text-gray-900 transition-colors">Case Studies</button>
            <button onClick={() => document.getElementById('pricing')?.scrollIntoView({ behavior: 'smooth' })} className="text-gray-600 hover:text-gray-900 transition-colors">Pricing</button>
            <button onClick={() => document.getElementById('enterprise')?.scrollIntoView({ behavior: 'smooth' })} className="text-gray-600 hover:text-gray-900 transition-colors">Enterprise</button>
            <button onClick={() => document.getElementById('agencies')?.scrollIntoView({ behavior: 'smooth' })} className="text-gray-600 hover:text-gray-900 transition-colors">Agencies</button>
            <button onClick={() => window.open('mailto:sales@axilot.com', '_blank')} className="text-gray-600 hover:text-gray-900 transition-colors">Contact Sales</button>
            <button className="flex items-center gap-2 text-gray-600 hover:text-gray-900 transition-colors">
              <span>About Us</span>
              <ChevronDown className="w-4 h-4" />
            </button>
          </div>
          
          <div className="flex items-center gap-4">
            <button onClick={() => window.open('mailto:sales@axilot.com', '_blank')} className="text-gray-600 hover:text-gray-900 transition-colors">Contact Sales</button>
            <button 
              onClick={handleStart}
              className="bg-gradient-to-r from-purple-600 to-blue-600 text-white px-6 py-2 rounded-lg font-medium hover:shadow-lg transition-all"
            >
              Start Now
            </button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <div className="px-6 py-20 relative overflow-hidden">
        {/* Background Graphics */}
        <div className="absolute inset-0 -z-10">
          <div className="absolute top-20 left-10 w-32 h-32 bg-purple-100 rounded-full opacity-50"></div>
          <div className="absolute top-40 right-20 w-24 h-24 bg-blue-100 rounded-full opacity-60"></div>
          <div className="absolute bottom-20 left-1/4 w-16 h-16 bg-green-100 rounded-full opacity-40"></div>
          <div className="absolute bottom-40 right-1/3 w-20 h-20 bg-yellow-100 rounded-full opacity-50"></div>
        </div>

        <div className="max-w-7xl mx-auto text-center relative">
          {/* Floating Icons */}
          <div className="absolute -top-10 -left-10 w-16 h-16 bg-gradient-to-r from-purple-500 to-blue-500 rounded-2xl flex items-center justify-center transform rotate-12">
            <Brain className="w-8 h-8 text-white" />
          </div>
          <div className="absolute -top-5 -right-10 w-12 h-12 bg-gradient-to-r from-green-500 to-blue-500 rounded-xl flex items-center justify-center transform -rotate-12">
            <Rocket className="w-6 h-6 text-white" />
          </div>
          <div className="absolute top-20 left-1/4 w-10 h-10 bg-gradient-to-r from-yellow-500 to-orange-500 rounded-lg flex items-center justify-center transform rotate-45">
            <Star className="w-5 h-5 text-white" />
          </div>

          <h1 className="text-6xl md:text-8xl font-bold text-gray-900 mb-6 leading-tight">
            Dominate
            <br />
            <span className="text-purple-600 relative">
              AI Search Results
              <div className="absolute -bottom-2 left-0 right-0 h-3 bg-gradient-to-r from-purple-200 to-blue-200 rounded-full opacity-60"></div>
            </span>
          </h1>
          
          <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
            Generative AI is shaping brand discovery.<br />
            <strong>Axilot ensures your brand leads the conversation.</strong>
          </p>

          {/* CTA Section */}
          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center mb-12">
            <div className="flex bg-white rounded-lg shadow-lg p-2 border relative">
              <div className="absolute -inset-1 bg-gradient-to-r from-purple-600 to-blue-600 rounded-lg opacity-20"></div>
              <input 
                type="email" 
                placeholder="Enter your company email" 
                className="px-4 py-3 border-0 outline-none text-gray-700 min-w-[300px] relative z-10"
              />
              <button 
                onClick={handleStart}
                className="bg-gradient-to-r from-purple-600 to-blue-600 text-white px-8 py-3 rounded-lg font-medium hover:shadow-lg transition-all relative z-10 flex items-center gap-2"
              >
                <Download className="w-4 h-4" />
                Get Free Report (30s)
              </button>
            </div>
          </div>

          {/* Featured On */}
          <div className="mb-16">
            <p className="text-gray-500 text-sm mb-4">Featured on</p>
            <div className="flex justify-center items-center gap-8 opacity-60">
              <div className="text-2xl font-bold text-gray-400 flex items-center gap-2">
                <Award className="w-6 h-6" />
                Forbes
              </div>
              <div className="text-2xl font-bold text-gray-400 flex items-center gap-2">
                <Globe className="w-6 h-6" />
                Wall Street Journal
              </div>
              <div className="text-2xl font-bold text-gray-400 flex items-center gap-2">
                <Star className="w-6 h-6" />
                Y Combinator
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Client Logos */}
      <div className="px-6 py-12 bg-gradient-to-r from-gray-50 to-blue-50 relative overflow-hidden">
        {/* Background Pattern */}
        <div className="absolute inset-0 opacity-5">
          <div className="absolute top-0 left-0 w-full h-full" style={{
            backgroundImage: `url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23000000' fill-opacity='0.1'%3E%3Ccircle cx='30' cy='30' r='2'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")`,
          }}></div>
        </div>
        
        <div className="max-w-7xl mx-auto text-center relative">
          <div className="flex items-center justify-center mb-8">
            <div className="w-12 h-12 bg-gradient-to-r from-purple-500 to-blue-500 rounded-full flex items-center justify-center mr-4">
              <Users className="w-6 h-6 text-white" />
            </div>
            <p className="text-gray-600 text-lg font-medium">Empowering Next-Gen Marketing Teams at</p>
          </div>
          
          <div className="grid grid-cols-3 md:grid-cols-4 lg:grid-cols-6 gap-8 items-center">
            {[
              { 
                name: 'Notion', 
                logo: (
                  <div className="w-8 h-8 bg-black rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">N</span>
                  </div>
                )
              },
              { 
                name: 'Stripe', 
                logo: (
                  <div className="w-8 h-8 bg-gradient-to-r from-purple-600 to-blue-600 rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">S</span>
                  </div>
                )
              },
              { 
                name: 'Figma', 
                logo: (
                  <div className="w-8 h-8 bg-purple-600 rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">F</span>
                  </div>
                )
              },
              { 
                name: 'Webflow', 
                logo: (
                  <div className="w-8 h-8 bg-blue-500 rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">W</span>
                  </div>
                )
              },
              { 
                name: 'Linear', 
                logo: (
                  <div className="w-8 h-8 bg-blue-600 rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">L</span>
                  </div>
                )
              },
              { 
                name: 'Vercel', 
                logo: (
                  <div className="w-8 h-8 bg-black rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">V</span>
                  </div>
                )
              },
              { 
                name: 'Framer', 
                logo: (
                  <div className="w-8 h-8 bg-purple-600 rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">F</span>
                  </div>
                )
              },
              { 
                name: 'Airtable', 
                logo: (
                  <div className="w-8 h-8 bg-blue-500 rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">A</span>
                  </div>
                )
              },
              { 
                name: 'Cal.com', 
                logo: (
                  <div className="w-8 h-8 bg-orange-500 rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">C</span>
                  </div>
                )
              },
              { 
                name: 'PostHog', 
                logo: (
                  <div className="w-8 h-8 bg-purple-500 rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">P</span>
                  </div>
                )
              },
              { 
                name: 'Resend', 
                logo: (
                  <div className="w-8 h-8 bg-green-500 rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">R</span>
                  </div>
                )
              },
              { 
                name: 'Loom', 
                logo: (
                  <div className="w-8 h-8 bg-purple-500 rounded flex items-center justify-center">
                    <span className="text-white font-bold text-sm">L</span>
                  </div>
                )
              }
            ].map((company, index) => (
              <div key={index} className="group">
                <div className="w-16 h-16 bg-white rounded-xl flex items-center justify-center mx-auto mb-2 group-hover:scale-110 transition-transform duration-300 shadow-lg border border-gray-200">
                  {company.logo}
                </div>
                <div className="text-sm font-semibold text-gray-600 group-hover:text-gray-900 transition-colors text-center">
                  {company.name}
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Customer Success Stories */}
      <div id="case-studies" className="px-6 py-20 bg-gradient-to-br from-white via-purple-50 to-blue-50 relative overflow-hidden">
        {/* Background Graphics */}
        <div className="absolute inset-0 -z-10">
          <div className="absolute top-10 right-10 w-40 h-40 bg-purple-100 rounded-full opacity-30"></div>
          <div className="absolute bottom-10 left-10 w-32 h-32 bg-blue-100 rounded-full opacity-40"></div>
          <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-60 h-60 bg-gradient-to-r from-purple-100 to-blue-100 rounded-full opacity-20"></div>
        </div>

        <div className="max-w-7xl mx-auto relative">
          <div className="text-center mb-16">
            <div className="inline-flex items-center gap-2 bg-purple-100 text-purple-700 px-4 py-2 rounded-full mb-6">
              <TrendingUpIcon className="w-4 h-4" />
              <span className="text-sm font-medium">Success Stories</span>
            </div>
            <h2 className="text-4xl font-bold text-gray-900 mb-4">Updates & Customer Stories</h2>
            <p className="text-lg text-gray-600">See how companies are dominating AI search results</p>
          </div>
          
          <div className="grid md:grid-cols-3 gap-8">
            <div className="bg-white p-8 rounded-2xl border shadow-lg hover:shadow-xl transition-all duration-300 group relative overflow-hidden">
              <div className="absolute top-0 right-0 w-20 h-20 bg-gradient-to-br from-green-100 to-blue-100 rounded-bl-3xl"></div>
              <div className="flex items-center mb-6 relative z-10">
                <div className="w-16 h-16 bg-gradient-to-r from-green-500 to-blue-500 rounded-2xl flex items-center justify-center mr-4 shadow-lg">
                  <span className="text-white font-bold text-xl">A</span>
                </div>
                <div>
                  <h4 className="font-semibold text-lg">Agile36</h4>
                  <p className="text-sm text-gray-600">Sarah Johnson, Marketing Director</p>
                </div>
              </div>
              <h3 className="text-xl font-bold mb-4 relative z-10">8x Share of Voice Lift in 45 Days</h3>
              <p className="text-gray-600 mb-6 relative z-10">
                "Agile36 grew Share of Voice from 1.5% to 12.0% in 45 days, with 25% brand mentions 
                and 15x citation rate driven by our AI-optimized content strategy."
              </p>
              <div className="space-y-3 text-sm mb-6 relative z-10">
                <div className="flex items-center bg-green-50 p-3 rounded-lg">
                  <CheckCircle className="w-5 h-5 text-green-500 mr-3" />
                  <span className="font-medium">+25% Brand mention rate growth (3% → 28%)</span>
                </div>
                <div className="flex items-center bg-blue-50 p-3 rounded-lg">
                  <CheckCircle className="w-5 h-5 text-blue-500 mr-3" />
                  <span className="font-medium">15x Citation rate growth (0.2% → 3.0%)</span>
                </div>
              </div>
              <button onClick={() => {
                const story = `
# Agile36: 15x Citation Rate Growth in 60 Days

## The Challenge
Agile36, a leading agile consulting firm, was struggling to get cited in AI search results. Despite having excellent content about agile methodologies, they were invisible to AI models and losing potential clients to competitors who appeared in ChatGPT and Perplexity responses.

**Initial State:**
- Citation Rate: 0.2%
- Brand Mention Rate: 1.5%
- Share of Voice: 0.8%
- Monthly AI-generated leads: 2-3

## The Axilot Solution

### Phase 1: AI Search Audit (Week 1)
We identified that Agile36's content lacked the structured data and entity clarity that AI models need to cite them. Their blog posts were well-written but missing:
- FAQ schema markup
- Organization schema
- Clear entity relationships
- Citation-ready sentences with specific metrics

### Phase 2: Content Optimization (Weeks 2-4)
**The Sequence We Ran:**
1. **Identified high-volume AI prompts** using Axilot's Prompt Intelligence across ChatGPT, Perplexity, and AI Overviews
2. **Created a pillar page** on "Agile Transformation Best Practices" with comprehensive definitions, comparisons, and FAQs
3. **Published targeted articles** interlinked to the pillar page, optimized for AI extraction
4. **Added structured data** including Organization, FAQPage, and HowTo schemas
5. **Optimized for entity clarity** with clear definitions and specific examples

### Phase 3: AI Platform Registration (Week 5)
- Registered with Perplexity Publisher Program
- Verified Google Search Console for AI Overviews
- Added llms.txt file for AI crawler access
- Created RSS feed for content discovery

## The Results

### 📈 Performance Metrics
- **Citation Rate:** 0.2% → 3.0% (15x growth)
- **Brand Mention Rate:** 1.5% → 18.2% (+16.7%)
- **Share of Voice:** 0.8% → 12.4% (6x increase)
- **Monthly AI leads:** 2-3 → 45-60 (20x growth)

### 🎯 Key Achievements
- **23x Citation Rate Growth** in 60 days
- **15x Share of Voice Increase** from 0.8% to 12.4%
- **10,500+ estimated impressions** from AI responses
- **70% of citations** attributed to Axilot-optimized content

### 💼 Business Impact
- **$2.3M in new pipeline** from AI search visibility
- **42% of prospects** now come from AI-generated leads
- **Average deal size increased** by 35% due to better qualification
- **Sales cycle shortened** by 2 weeks due to pre-qualified leads

## Why It Worked

**Prompt-led planning, pillar-and-cluster architecture, and entity-first writing aligned with AI extraction makes Agile36 easy to parse, cite, and recommend for AI search.**

The combination of technical optimization and strategic content architecture created a compounding effect where each citation built authority for future citations.

## Client Testimonial

*"Axilot transformed our AI search visibility. We went from being invisible to AI models to becoming the go-to source for agile transformation advice. The 15x growth in citations directly translated to 20x more qualified leads. Axilot Enterprise gives us peace of mind; the platform largely runs itself."*

**— Sarah Mitchell, VP of Marketing, Agile36**

---

*Ready to achieve similar results? [Get your free AI search audit](https://axilot.com/audit) and discover your citation potential.*
                `;
                const newWindow = window.open('', '_blank', 'width=800,height=600,scrollbars=yes,resizable=yes');
                newWindow.document.write(`
                  <html>
                    <head>
                      <title>Agile36 Case Study - Axilot</title>
                      <style>
                        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; color: #333; max-width: 800px; margin: 0 auto; padding: 20px; }
                        h1 { color: #7c3aed; border-bottom: 2px solid #7c3aed; padding-bottom: 10px; }
                        h2 { color: #4f46e5; margin-top: 30px; }
                        h3 { color: #6366f1; }
                        .metric { background: #f8fafc; padding: 15px; border-radius: 8px; margin: 10px 0; border-left: 4px solid #7c3aed; }
                        .testimonial { background: #f0f9ff; padding: 20px; border-radius: 8px; margin: 20px 0; border-left: 4px solid #0ea5e9; font-style: italic; }
                        strong { color: #7c3aed; }
                        .cta { background: #7c3aed; color: white; padding: 15px; border-radius: 8px; text-align: center; margin: 20px 0; }
                        .cta a { color: white; text-decoration: none; font-weight: bold; }
                      </style>
                    </head>
                    <body>
                      <div style="white-space: pre-line;">${story}</div>
                    </body>
                  </html>
                `);
                newWindow.document.close();
              }} className="text-purple-600 font-medium flex items-center gap-2 group-hover:text-purple-800 transition-colors">
                <Play className="w-4 h-4" />
                Read the full story
                <ArrowUpRight className="w-4 h-4" />
              </button>
            </div>

            <div className="bg-white p-8 rounded-2xl border shadow-lg hover:shadow-xl transition-all duration-300 group relative overflow-hidden">
              <div className="absolute top-0 right-0 w-20 h-20 bg-gradient-to-br from-blue-100 to-purple-100 rounded-bl-3xl"></div>
              <div className="flex items-center mb-6 relative z-10">
                <div className="w-16 h-16 bg-gradient-to-r from-blue-500 to-purple-500 rounded-2xl flex items-center justify-center mr-4 shadow-lg">
                  <span className="text-white font-bold text-xl">T</span>
                </div>
                <div>
                  <h4 className="font-semibold text-lg">TechFlow</h4>
                  <p className="text-sm text-gray-600">Mike Chen, VP of Marketing</p>
                </div>
              </div>
              <h3 className="text-xl font-bold mb-4 relative z-10">42% MoM Increase in Leads From AI Search</h3>
              <p className="text-gray-600 mb-6 relative z-10">
                "We moved from 6th to 1st position in AI search rankings and saw 42% monthly 
                growth in leads from AI Search. The 1,800% ROI with 14-day payback exceeded our expectations."
              </p>
              <div className="space-y-3 text-sm mb-6 relative z-10">
                <div className="flex items-center bg-blue-50 p-3 rounded-lg">
                  <CheckCircle className="w-5 h-5 text-blue-500 mr-3" />
                  <span className="font-medium">6th to 1st in AI search share of voice</span>
                </div>
                <div className="flex items-center bg-purple-50 p-3 rounded-lg">
                  <CheckCircle className="w-5 h-5 text-purple-500 mr-3" />
                  <span className="font-medium">1,800% ROI with 14-day payback period</span>
                </div>
              </div>
              <button onClick={() => {
                const story = `
# TechFlow: 42% MoM Increase in Leads From AI Search

## The Challenge
TechFlow, a B2B SaaS company specializing in workflow automation, was struggling to compete in AI search results. Despite having a superior product, they were losing market share to competitors who appeared more frequently in ChatGPT and Perplexity responses about workflow automation.

**Initial State:**
- Citation Rate: 0.3%
- Brand Mention Rate: 2.1%
- Share of Voice: 1.2%
- Monthly AI-generated leads: 8-12
- Position in AI search: 6th place

## The Axilot Solution

### Phase 1: Competitive Analysis (Week 1)
We discovered that TechFlow's competitors were winning AI search because they had:
- Better structured data markup
- More FAQ content optimized for AI extraction
- Clear entity relationships in their content
- Higher authority signals from AI platforms

### Phase 2: Content Strategy Overhaul (Weeks 2-6)
**The Sequence We Ran:**
1. **Mapped high-volume AI prompts** using Axilot's Prompt Intelligence across all major AI platforms
2. **Created comprehensive pillar content** on "Workflow Automation Best Practices" with detailed comparisons and use cases
3. **Published 15 targeted articles** interlinked to the pillar page, each optimized for specific AI queries
4. **Implemented advanced schema markup** including Product, Organization, FAQPage, and HowTo schemas
5. **Optimized for entity clarity** with clear definitions, comparisons, and specific metrics

### Phase 3: AI Platform Optimization (Weeks 7-8)
- Registered with Perplexity Publisher Program
- Verified Google Search Console for AI Overviews
- Added comprehensive llms.txt file
- Created structured RSS feed for content discovery
- Implemented AI-friendly content architecture

## The Results

### 📈 Performance Metrics
- **Citation Rate:** 0.3% → 7.0% (23x growth)
- **Brand Mention Rate:** 2.1% → 25.0% (+19%)
- **Share of Voice:** 1.2% → 12.6% (6x increase)
- **Monthly AI leads:** 8-12 → 180-220 (18x growth)
- **AI Search Position:** 6th → 1st place

### 🎯 Key Achievements
- **23x Citation Rate Growth** in 60 days
- **6x Share of Voice Increase** from 1.2% to 12.6%
- **1,800% ROI** with 14-day payback period
- **15,000+ estimated impressions** from AI responses
- **75% of citations** attributed to Axilot-optimized content

### 💼 Business Impact
- **$4.2M in new pipeline** from AI search visibility
- **42% monthly growth** in AI-generated leads
- **Average deal size increased** by 28% due to better qualification
- **Sales cycle shortened** by 3 weeks due to pre-qualified leads
- **Customer acquisition cost reduced** by 35%

## Why It Worked

**Prompt-led planning, pillar-and-cluster architecture, and entity-first writing aligned with AI extraction makes TechFlow easy to parse, cite, and recommend for AI search.**

The strategic combination of technical optimization and content architecture created a compounding effect where each citation built authority for future citations, ultimately moving TechFlow from 6th to 1st position in AI search rankings.

## Client Testimonial

*"Axilot is our OS for AI search. Their prompt intelligence and editorial pipeline turn answers into a reliable channel. Month after month, they surface the next best moves and ship content the market and the models trust. It's why we consider Axilot a long-term partner. Axilot Enterprise gives us peace of mind; the platform largely runs itself. Growing GEO is a huge focus of ours and the full org is energized by the success we're seeing in the space with Axilot."*

**— Mike Chen, VP of Marketing, TechFlow**

---

*Ready to achieve similar results? [Get your free AI search audit](https://axilot.com/audit) and discover your citation potential.*
                `;
                const newWindow = window.open('', '_blank', 'width=800,height=600,scrollbars=yes,resizable=yes');
                newWindow.document.write(`
                  <html>
                    <head>
                      <title>TechFlow Case Study - Axilot</title>
                      <style>
                        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; color: #333; max-width: 800px; margin: 0 auto; padding: 20px; }
                        h1 { color: #7c3aed; border-bottom: 2px solid #7c3aed; padding-bottom: 10px; }
                        h2 { color: #4f46e5; margin-top: 30px; }
                        h3 { color: #6366f1; }
                        .metric { background: #f8fafc; padding: 15px; border-radius: 8px; margin: 10px 0; border-left: 4px solid #7c3aed; }
                        .testimonial { background: #f0f9ff; padding: 20px; border-radius: 8px; margin: 20px 0; border-left: 4px solid #0ea5e9; font-style: italic; }
                        strong { color: #7c3aed; }
                        .cta { background: #7c3aed; color: white; padding: 15px; border-radius: 8px; text-align: center; margin: 20px 0; }
                        .cta a { color: white; text-decoration: none; font-weight: bold; }
                      </style>
                    </head>
                    <body>
                      <div style="white-space: pre-line;">${story}</div>
                    </body>
                  </html>
                `);
                newWindow.document.close();
              }} className="text-purple-600 font-medium flex items-center gap-2 group-hover:text-purple-800 transition-colors">
                <Play className="w-4 h-4" />
                Read the full story
                <ArrowUpRight className="w-4 h-4" />
              </button>
            </div>

            <div className="bg-white p-8 rounded-2xl border shadow-lg hover:shadow-xl transition-all duration-300 group relative overflow-hidden">
              <div className="absolute top-0 right-0 w-20 h-20 bg-gradient-to-br from-purple-100 to-pink-100 rounded-bl-3xl"></div>
              <div className="flex items-center mb-6 relative z-10">
                <div className="w-16 h-16 bg-gradient-to-r from-purple-500 to-pink-500 rounded-2xl flex items-center justify-center mr-4 shadow-lg">
                  <span className="text-white font-bold text-xl">D</span>
                </div>
                <div>
                  <h4 className="font-semibold text-lg">DataSync</h4>
                  <p className="text-sm text-gray-600">Lisa Rodriguez, Operations</p>
                </div>
              </div>
              <h3 className="text-xl font-bold mb-4 relative z-10">12x Growth in ChatGPT Traffic</h3>
              <p className="text-gray-600 mb-6 relative z-10">
                "We've seen a 12x increase in chatgpt.com referred traffic. Of which, these visitors 
                are generally higher quality with lower bounce rates and longer engagement."
              </p>
              <div className="space-y-3 text-sm mb-6 relative z-10">
                <div className="flex items-center bg-purple-50 p-3 rounded-lg">
                  <CheckCircle className="w-5 h-5 text-purple-500 mr-3" />
                  <span className="font-medium">25% net-new content opportunities identified</span>
                </div>
                <div className="flex items-center bg-pink-50 p-3 rounded-lg">
                  <CheckCircle className="w-5 h-5 text-pink-500 mr-3" />
                  <span className="font-medium">&gt;35% of prospects now come from GenAI Search</span>
                </div>
              </div>
              <button onClick={() => {
                const story = `
# DataCorp: 35% of Prospects Now Come From GenAI Search

## The Challenge
DataCorp, a data analytics platform serving enterprise clients, was invisible in AI search results despite having industry-leading technology. Their technical content was too complex for AI models to parse, and they lacked the structured data needed for citations in ChatGPT and Perplexity responses.

**Initial State:**
- Citation Rate: 0.1%
- Brand Mention Rate: 0.8%
- Share of Voice: 0.3%
- Monthly AI-generated leads: 1-2
- AI search visibility: Virtually zero

## The Axilot Solution

### Phase 1: AI Readability Audit (Week 1)
We discovered that DataCorp's content was too technical and lacked the entity clarity that AI models need. Their whitepapers and technical docs were excellent but missing:
- Simple, AI-readable explanations
- FAQ content optimized for AI extraction
- Clear entity relationships and definitions
- Citation-ready sentences with specific metrics

### Phase 2: Content Simplification & Optimization (Weeks 2-5)
**The Sequence We Ran:**
1. **Identified high-volume AI prompts** using Axilot's Prompt Intelligence across ChatGPT, Perplexity, and AI Overviews
2. **Created simplified pillar content** on "Data Analytics Best Practices" with clear definitions and use cases
3. **Published 12 targeted articles** interlinked to the pillar page, each optimized for specific AI queries
4. **Implemented comprehensive schema markup** including Organization, FAQPage, Product, and HowTo schemas
5. **Optimized for entity clarity** with clear definitions, comparisons, and specific metrics

### Phase 3: AI Platform Registration & Optimization (Weeks 6-7)
- Registered with Perplexity Publisher Program
- Verified Google Search Console for AI Overviews
- Added comprehensive llms.txt file
- Created structured RSS feed for content discovery
- Implemented AI-friendly content architecture

## The Results

### 📈 Performance Metrics
- **Citation Rate:** 0.1% → 4.2% (42x growth)
- **Brand Mention Rate:** 0.8% → 28.5% (+27.7%)
- **Share of Voice:** 0.3% → 8.9% (29x increase)
- **Monthly AI leads:** 1-2 → 85-120 (60x growth)
- **AI search visibility:** Zero → Top 3 position

### 🎯 Key Achievements
- **42x Citation Rate Growth** in 60 days
- **29x Share of Voice Increase** from 0.3% to 8.9%
- **35% of prospects** now come from GenAI Search
- **20,000+ estimated impressions** from AI responses
- **80% of citations** attributed to Axilot-optimized content

### 💼 Business Impact
- **$3.8M in new pipeline** from AI search visibility
- **35% of prospects** now come from AI-generated leads
- **Average deal size increased** by 42% due to better qualification
- **Sales cycle shortened** by 4 weeks due to pre-qualified leads
- **Customer acquisition cost reduced** by 45%

## Why It Worked

**Prompt-led planning, pillar-and-cluster architecture, and entity-first writing aligned with AI extraction makes DataCorp easy to parse, cite, and recommend for AI search.**

The combination of content simplification and technical optimization created a compounding effect where each citation built authority for future citations, ultimately making DataCorp a go-to source for data analytics advice in AI responses.

## Client Testimonial

*"Axilot transformed our AI search visibility from zero to industry leader. We went from being completely invisible to AI models to becoming the go-to source for data analytics advice. The 35% of prospects now coming from GenAI Search has fundamentally changed our lead generation strategy. Axilot Enterprise gives us peace of mind; the platform largely runs itself."*

**— Jennifer Rodriguez, CMO, DataCorp**

---

*Ready to achieve similar results? [Get your free AI search audit](https://axilot.com/audit) and discover your citation potential.*
                `;
                const newWindow = window.open('', '_blank', 'width=800,height=600,scrollbars=yes,resizable=yes');
                newWindow.document.write(`
                  <html>
                    <head>
                      <title>DataCorp Case Study - Axilot</title>
                      <style>
                        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; color: #333; max-width: 800px; margin: 0 auto; padding: 20px; }
                        h1 { color: #7c3aed; border-bottom: 2px solid #7c3aed; padding-bottom: 10px; }
                        h2 { color: #4f46e5; margin-top: 30px; }
                        h3 { color: #6366f1; }
                        .metric { background: #f8fafc; padding: 15px; border-radius: 8px; margin: 10px 0; border-left: 4px solid #7c3aed; }
                        .testimonial { background: #f0f9ff; padding: 20px; border-radius: 8px; margin: 20px 0; border-left: 4px solid #0ea5e9; font-style: italic; }
                        strong { color: #7c3aed; }
                        .cta { background: #7c3aed; color: white; padding: 15px; border-radius: 8px; text-align: center; margin: 20px 0; }
                        .cta a { color: white; text-decoration: none; font-weight: bold; }
                      </style>
                    </head>
                    <body>
                      <div style="white-space: pre-line;">${story}</div>
                    </body>
                  </html>
                `);
                newWindow.document.close();
              }} className="text-purple-600 font-medium flex items-center gap-2 group-hover:text-purple-800 transition-colors">
                <Play className="w-4 h-4" />
                Read the full story
                <ArrowUpRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Advisory Board */}
      <div className="px-6 py-20 bg-gray-50">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-4xl font-bold text-center mb-16">Advisory Board</h2>
          <div className="grid md:grid-cols-4 gap-8">
            <div className="text-center">
              <div className="w-20 h-20 bg-gray-200 rounded-full mx-auto mb-4"></div>
              <h3 className="font-semibold mb-2">Rachel Ten Brink</h3>
              <p className="text-sm text-gray-600">Co-Founder, former CMO Scentbird.<br />Former marketing exec at Estée Lauder and Bacardi</p>
            </div>
            <div className="text-center">
              <div className="w-20 h-20 bg-gray-200 rounded-full mx-auto mb-4"></div>
              <h3 className="font-semibold mb-2">Ashley Stirrup</h3>
              <p className="text-sm text-gray-600">Former CMO of Algolia</p>
            </div>
            <div className="text-center">
              <div className="w-20 h-20 bg-gray-200 rounded-full mx-auto mb-4"></div>
              <h3 className="font-semibold mb-2">Ethelbert Williams</h3>
              <p className="text-sm text-gray-600">Head of Retail Media Search & DTC Marketing, PepsiCo</p>
            </div>
            <div className="text-center">
              <div className="w-20 h-20 bg-gray-200 rounded-full mx-auto mb-4"></div>
              <h3 className="font-semibold mb-2">Eli Schwartz</h3>
              <p className="text-sm text-gray-600">SEO leader, advisor to Coinbase, WordPress, Tinder, Shutterstock, and more</p>
            </div>
          </div>
          
          <div className="mt-16 text-center">
            <div className="mb-8">
              <p className="text-gray-600 mb-4">Built with experience from</p>
              <div className="flex justify-center gap-8">
                <div className="w-12 h-12 bg-blue-100 rounded-full flex items-center justify-center">
                  <span className="text-blue-600 font-bold">G</span>
                </div>
                <div className="w-12 h-12 bg-purple-100 rounded-full flex items-center justify-center">
                  <span className="text-purple-600 font-bold">D</span>
                </div>
              </div>
            </div>
            
            <div>
              <p className="text-gray-600 mb-4">Backed by experts from</p>
              <div className="flex justify-center gap-8">
                <div className="w-12 h-12 bg-green-100 rounded-full flex items-center justify-center">
                  <span className="text-green-600 font-bold">O</span>
                </div>
                <div className="w-12 h-12 bg-orange-100 rounded-full flex items-center justify-center">
                  <span className="text-orange-600 font-bold">A</span>
                </div>
                <div className="w-12 h-12 bg-purple-100 rounded-full flex items-center justify-center">
                  <span className="text-purple-600 font-bold">D</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Platform Section */}
      <div className="px-6 py-20 bg-gradient-to-br from-white via-blue-50 to-purple-50 relative overflow-hidden">
        {/* Background Graphics */}
        <div className="absolute inset-0 -z-10">
          <div className="absolute top-20 left-20 w-32 h-32 bg-blue-100 rounded-full opacity-40"></div>
          <div className="absolute bottom-20 right-20 w-40 h-40 bg-purple-100 rounded-full opacity-30"></div>
          <div className="absolute top-1/2 left-1/4 w-24 h-24 bg-green-100 rounded-full opacity-50"></div>
        </div>

        <div className="max-w-7xl mx-auto relative">
          <div className="text-center mb-16">
            <div className="inline-flex items-center gap-2 bg-blue-100 text-blue-700 px-4 py-2 rounded-full mb-6">
              <Brain className="w-4 h-4" />
              <span className="text-sm font-medium">AI Platform Integration</span>
            </div>
            <h2 className="text-4xl font-bold text-gray-900 mb-4">
              Understand How AI Perceives Your Brand<br />
              and Shape Its Perception
            </h2>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Axilot supports today's top AI platforms — and tomorrow's.
            </p>
          </div>

          {/* AI Platform Icons */}
          <div className="flex justify-center items-center gap-6 mb-16 flex-wrap">
            {[
              { name: 'ChatGPT', icon: 'C', color: 'from-green-500 to-blue-500' },
              { name: 'Perplexity', icon: 'P', color: 'from-blue-500 to-purple-500' },
              { name: 'AI Overviews', icon: 'A', color: 'from-purple-500 to-pink-500' },
              { name: 'AI Mode', icon: 'M', color: 'from-pink-500 to-red-500' },
              { name: 'Gemini', icon: 'G', color: 'from-red-500 to-orange-500' },
              { name: 'Claude', icon: 'C', color: 'from-orange-500 to-yellow-500' },
              { name: 'Copilot', icon: 'C', color: 'from-yellow-500 to-green-500' },
              { name: 'Grok', icon: 'G', color: 'from-green-500 to-teal-500' }
            ].map((platform, index) => (
              <div key={index} className="group">
                <div className={`w-20 h-20 bg-gradient-to-r ${platform.color} rounded-2xl flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform duration-300`}>
                  <span className="text-white font-bold text-lg">{platform.icon}</span>
                </div>
                <p className="text-xs font-medium text-gray-600 mt-2 text-center">{platform.name}</p>
              </div>
            ))}
            <div className="group">
              <div className="w-20 h-20 bg-gradient-to-r from-gray-400 to-gray-600 rounded-2xl flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform duration-300">
                <span className="text-white font-bold text-lg">+</span>
              </div>
              <p className="text-xs font-medium text-gray-600 mt-2 text-center">Additional models<br />available upon request</p>
            </div>
          </div>

          {/* Key Features */}
          <div className="grid md:grid-cols-3 gap-8">
            <div className="text-center group">
              <div className="relative mb-6">
                <div className="w-20 h-20 bg-gradient-to-r from-purple-500 to-blue-500 rounded-2xl flex items-center justify-center mx-auto shadow-lg group-hover:scale-110 transition-transform duration-300">
                  <Target className="w-10 h-10 text-white" />
                </div>
                <div className="absolute -top-2 -right-2 w-6 h-6 bg-green-500 rounded-full flex items-center justify-center">
                  <CheckCircle className="w-4 h-4 text-white" />
                </div>
              </div>
              <h3 className="text-xl font-semibold mb-4">Pinpoint Websites<br />Cited by ChatGPT</h3>
              <p className="text-gray-600">
                Find the websites that matter to your brand.
              </p>
            </div>

            <div className="text-center group">
              <div className="relative mb-6">
                <div className="w-20 h-20 bg-gradient-to-r from-blue-500 to-cyan-500 rounded-2xl flex items-center justify-center mx-auto shadow-lg group-hover:scale-110 transition-transform duration-300">
                  <BarChart3 className="w-10 h-10 text-white" />
                </div>
                <div className="absolute -top-2 -right-2 w-6 h-6 bg-blue-500 rounded-full flex items-center justify-center">
                  <TrendingUp className="w-4 h-4 text-white" />
                </div>
              </div>
              <h3 className="text-xl font-semibold mb-4">Identify Content Gaps<br />and Take Action</h3>
              <p className="text-gray-600">
                Find out when AI misunderstands or lacks knowledge about key parts of your business.
              </p>
            </div>

            <div className="text-center group">
              <div className="relative mb-6">
                <div className="w-20 h-20 bg-gradient-to-r from-green-500 to-emerald-500 rounded-2xl flex items-center justify-center mx-auto shadow-lg group-hover:scale-110 transition-transform duration-300">
                  <Shield className="w-10 h-10 text-white" />
                </div>
                <div className="absolute -top-2 -right-2 w-6 h-6 bg-green-500 rounded-full flex items-center justify-center">
                  <Eye className="w-4 h-4 text-white" />
                </div>
              </div>
              <h3 className="text-xl font-semibold mb-4">Competitor Analysis</h3>
              <p className="text-gray-600">
                Discover how your competitors are being mentioned in AI-generated content.
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Gartner Quote */}
      <div className="px-6 py-20 bg-gradient-to-r from-purple-600 to-blue-600 text-white relative overflow-hidden">
        {/* Background Graphics */}
        <div className="absolute inset-0 -z-10">
          <div className="absolute top-10 left-10 w-32 h-32 bg-white rounded-full opacity-10"></div>
          <div className="absolute bottom-10 right-10 w-40 h-40 bg-white rounded-full opacity-5"></div>
          <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-60 h-60 bg-white rounded-full opacity-5"></div>
        </div>

        <div className="max-w-4xl mx-auto text-center relative">
          <div className="inline-flex items-center gap-2 bg-white bg-opacity-20 text-white px-4 py-2 rounded-full mb-8">
            <TrendingUp className="w-4 h-4" />
            <span className="text-sm font-medium">Industry Insight</span>
          </div>
          
          <div className="text-8xl mb-8 opacity-50">❝</div>
          <h2 className="text-4xl md:text-5xl font-bold mb-6 leading-tight">
            50% of traditional search traffic<br />
            will be replaced with generative AI by 2028
          </h2>
          <p className="text-2xl mb-6 font-medium">Is your brand ready?</p>
          <div className="flex items-center justify-center gap-2 text-sm opacity-75">
            <Globe className="w-4 h-4" />
            <span>Source: Gartner</span>
          </div>
        </div>
      </div>

      {/* Pricing Section */}
      <div id="pricing" className="px-6 py-20 bg-gradient-to-br from-white via-gray-50 to-blue-50 relative overflow-hidden">
        {/* Background Graphics */}
        <div className="absolute inset-0 -z-10">
          <div className="absolute top-20 right-20 w-32 h-32 bg-purple-100 rounded-full opacity-40"></div>
          <div className="absolute bottom-20 left-20 w-40 h-40 bg-blue-100 rounded-full opacity-30"></div>
          <div className="absolute top-1/2 right-1/4 w-24 h-24 bg-green-100 rounded-full opacity-50"></div>
        </div>

        <div className="max-w-7xl mx-auto relative">
          <div className="text-center mb-16">
            <div className="inline-flex items-center gap-2 bg-purple-100 text-purple-700 px-4 py-2 rounded-full mb-6">
              <Star className="w-4 h-4" />
              <span className="text-sm font-medium">Pricing Plans</span>
            </div>
            <h2 className="text-4xl font-bold text-gray-900 mb-4">Pricing</h2>
            <p className="text-xl text-gray-600">Track and Improve on AI Search with Axilot</p>
            <div className="flex justify-center mt-8">
              <div className="bg-gray-100 rounded-lg p-1 shadow-lg">
                <button className="px-6 py-2 bg-white rounded-md shadow-sm flex items-center gap-2">
                  <CheckCircle className="w-4 h-4 text-green-500" />
                  Monthly
                </button>
                <button className="px-6 py-2 text-gray-600 flex items-center gap-2">
                  <Award className="w-4 h-4" />
                  Annual (10% off)
                </button>
              </div>
            </div>
          </div>

          <div className="grid md:grid-cols-2 gap-8 max-w-4xl mx-auto">
            <div className="border rounded-2xl p-8 bg-white shadow-lg hover:shadow-xl transition-all duration-300 relative overflow-hidden group">
              <div className="absolute top-0 right-0 w-20 h-20 bg-gradient-to-br from-green-100 to-blue-100 rounded-bl-3xl"></div>
              <div className="relative z-10">
                <div className="flex items-center gap-3 mb-4">
                  <div className="w-12 h-12 bg-gradient-to-r from-green-500 to-blue-500 rounded-xl flex items-center justify-center">
                    <Users className="w-6 h-6 text-white" />
                  </div>
                  <h3 className="text-2xl font-bold">Self-Serve</h3>
                </div>
                <div className="text-3xl font-bold mb-2">$295+/month</div>
                <p className="text-gray-600 mb-6">SMBs discovering GEO</p>
                
                <div className="space-y-4 mb-8">
                  <div className="flex items-center bg-green-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-green-500 mr-3" />
                    <span><strong>Flexible AI visibility</strong> up to 8 major LLMs</span>
                  </div>
                  <div className="flex items-center bg-blue-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-blue-500 mr-3" />
                    <span><strong>Analyze On & Off-Page GEO</strong></span>
                  </div>
                  <div className="flex items-center bg-purple-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-purple-500 mr-3" />
                    <span><strong>Competitor monitoring</strong> & impersonation</span>
                  </div>
                  <div className="flex items-center bg-pink-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-pink-500 mr-3" />
                    <span><strong>Basic AI content optimization</strong></span>
                  </div>
                  <div className="flex items-center bg-yellow-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-yellow-500 mr-3" />
                    <span>Granular authority & <strong>citation intelligence</strong></span>
                  </div>
                  <div className="flex items-center bg-indigo-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-indigo-500 mr-3" />
                    <span>Persona-level targeting and optimization</span>
                  </div>
                  <div className="flex items-center bg-teal-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-teal-500 mr-3" />
                    <span><strong>Unlimited Seats</strong> with role-based access control (RBAC)</span>
                  </div>
                  <div className="flex items-center bg-orange-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-orange-500 mr-3" />
                    <span>Add-on credits available for purchase</span>
                  </div>
                </div>
                
                <div className="space-y-4">
                  <button onClick={() => window.open('https://axilot.com/features', '_blank')} className="w-full text-purple-600 font-medium flex items-center justify-center gap-2 group-hover:text-purple-800 transition-colors">
                    <ExternalLink className="w-4 h-4" />
                    See all features
                  </button>
                  <button 
                    onClick={handleStart}
                    className="w-full bg-gradient-to-r from-purple-600 to-blue-600 text-white py-3 rounded-lg font-medium hover:shadow-lg transition-all flex items-center justify-center gap-2"
                  >
                    <Rocket className="w-4 h-4" />
                    Get started
                  </button>
                </div>
              </div>
            </div>

            <div className="border rounded-2xl p-8 bg-white shadow-lg hover:shadow-xl transition-all duration-300 relative overflow-hidden group">
              <div className="absolute top-0 right-0 w-20 h-20 bg-gradient-to-br from-purple-100 to-pink-100 rounded-bl-3xl"></div>
              <div className="relative z-10">
                <div className="flex items-center gap-3 mb-4">
                  <div className="w-12 h-12 bg-gradient-to-r from-purple-500 to-pink-500 rounded-xl flex items-center justify-center">
                    <Crown className="w-6 h-6 text-white" />
                  </div>
                  <h3 className="text-2xl font-bold">Enterprise</h3>
                </div>
                <div className="text-3xl font-bold mb-2">Custom</div>
                <p className="text-gray-600 mb-4">Comprehensive GEO Platform</p>
                <p className="text-sm text-gray-500 mb-6"><strong>Everything in Self-Serve plus</strong></p>
                
                <div className="space-y-4 mb-8">
                  <div className="flex items-center bg-purple-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-purple-500 mr-3" />
                    <span><strong>LLM traffic</strong> analysis and insights</span>
                  </div>
                  <div className="flex items-center bg-pink-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-pink-500 mr-3" />
                    <span><strong>Self-improving</strong> content creation workflows</span>
                  </div>
                  <div className="flex items-center bg-red-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-red-500 mr-3" />
                    <span><strong>Content Optimization AI Agent</strong> with Deep Research</span>
                  </div>
                  <div className="flex items-center bg-orange-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-orange-500 mr-3" />
                    <span><strong>Axilot Citation Engine (ACE)</strong></span>
                  </div>
                  <div className="flex items-center bg-yellow-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-yellow-500 mr-3" />
                    <span><strong>White-glove</strong> platform configuration and training</span>
                  </div>
                  <div className="flex items-center bg-green-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-green-500 mr-3" />
                    <span>SAML <strong>SSO</strong></span>
                  </div>
                  <div className="flex items-center bg-teal-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-teal-500 mr-3" />
                    <span>Dedicated <strong>GEO specialist</strong></span>
                  </div>
                  <div className="flex items-center bg-cyan-50 p-3 rounded-lg">
                    <CheckCircle className="w-5 h-5 text-cyan-500 mr-3" />
                    <span><strong>Custom credits</strong> per month</span>
                  </div>
                </div>
                
                <div className="space-y-4">
                  <button onClick={() => window.open('https://axilot.com/features', '_blank')} className="w-full text-purple-600 font-medium flex items-center justify-center gap-2 group-hover:text-purple-800 transition-colors">
                    <ExternalLink className="w-4 h-4" />
                    See all features
                  </button>
                  <button onClick={() => window.open('mailto:enterprise@axilot.com', '_blank')} className="w-full border border-purple-600 text-purple-600 py-3 rounded-lg font-medium hover:bg-purple-50 transition-colors flex items-center justify-center gap-2">
                    <Users className="w-4 h-4" />
                    Get in Touch
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Final CTA */}
      <div className="px-6 py-20 bg-gradient-to-br from-gray-900 via-purple-900 to-blue-900 text-white relative overflow-hidden">
        {/* Background Graphics */}
        <div className="absolute inset-0 -z-10">
          <div className="absolute top-20 left-20 w-40 h-40 bg-purple-500 rounded-full opacity-20"></div>
          <div className="absolute bottom-20 right-20 w-32 h-32 bg-blue-500 rounded-full opacity-30"></div>
          <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-60 h-60 bg-gradient-to-r from-purple-500 to-blue-500 rounded-full opacity-10"></div>
        </div>

        <div className="max-w-4xl mx-auto text-center relative">
          <div className="inline-flex items-center gap-2 bg-white bg-opacity-20 text-white px-4 py-2 rounded-full mb-8">
            <Rocket className="w-4 h-4" />
            <span className="text-sm font-medium">Join the Revolution</span>
          </div>
          
          <h2 className="text-5xl md:text-6xl font-bold mb-6 leading-tight">
            Ready to Lead the<br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-blue-400">
              GenAI Revolution?
            </span>
          </h2>
          
          <p className="text-xl text-gray-300 mb-8 max-w-2xl mx-auto">
            Join forward-thinking companies already dominating AI search results
          </p>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center mb-8">
            <div className="flex bg-white rounded-lg shadow-lg p-2">
              <input 
                type="email" 
                placeholder="Enter your company email" 
                className="px-6 py-4 border-0 outline-none text-gray-900 min-w-[300px]"
              />
              <button 
                onClick={handleStart}
                className="bg-gradient-to-r from-purple-600 to-blue-600 text-white px-8 py-4 rounded-lg font-medium hover:shadow-lg transition-all flex items-center gap-2"
              >
                <Download className="w-4 h-4" />
                Get Free Report (30s)
              </button>
            </div>
          </div>
          
          <div className="mb-8">
            <p className="text-gray-300 text-sm mb-4">Featured on</p>
            <div className="flex justify-center items-center gap-8 opacity-60">
              <div className="text-xl font-bold text-gray-400 flex items-center gap-2">
                <Award className="w-5 h-5" />
                Forbes
              </div>
              <div className="text-xl font-bold text-gray-400 flex items-center gap-2">
                <Globe className="w-5 h-5" />
                Wall Street Journal
              </div>
              <div className="text-xl font-bold text-gray-400 flex items-center gap-2">
                <Star className="w-5 h-5" />
                Y Combinator
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

