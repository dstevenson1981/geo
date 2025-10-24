"""
Technical Scanner - Wrapper for existing GEO technical scanner
Integrates with the existing comprehensive scanner functionality
"""
import os
import sys
import json
import logging
from typing import Dict, List, Optional
from datetime import datetime

# Add the parent directory to path to import the existing scanner
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Try to import the existing scanner
try:
    from rube_geo_scanner import CompleteGEOScanner
    SCANNER_AVAILABLE = True
except ImportError:
    logger.warning("Existing scanner not found - using mock implementation")
    SCANNER_AVAILABLE = False


class TechnicalScanner:
    """Wrapper for the existing comprehensive GEO technical scanner"""
    
    def __init__(self):
        """Initialize the technical scanner"""
        self.scanner = None
        logger.info("TechnicalScanner initialized")
    
    def scan(self, url: str) -> Dict:
        """
        Run comprehensive technical GEO scan
        
        Args:
            url: Website URL to scan
            
        Returns:
            Structured scan results with scores and recommendations
        """
        logger.info(f"Starting technical scan for {url}")
        
        if not SCANNER_AVAILABLE:
            logger.warning("Using mock scanner - replace with your actual scanner")
            return self._create_mock_result(url)
        
        try:
            # Initialize and run the existing scanner
            self.scanner = CompleteGEOScanner(url)
            results = self.scanner.scan()
            
            if "error" in results:
                return self._create_error_result(str(results["error"]))
            
            # Transform the results into our structured format
            structured_results = self._transform_results(results)
            
            logger.info(f"Technical scan completed - Overall score: {structured_results['overall_score']}/100")
            return structured_results
            
        except Exception as e:
            logger.error(f"Technical scan failed: {str(e)}")
            return self._create_error_result(str(e))
    
    def _transform_results(self, raw_results: Dict) -> Dict:
        """
        Transform the existing scanner results into our structured format
        """
        # Extract category scores
        category_scores = {}
        for category in raw_results.get("categories", []):
            category_name = self._normalize_category_name(category["name"])
            category_scores[category_name] = category["score"]
        
        # Extract issues by priority
        critical_issues = []
        high_priority_issues = []
        medium_priority_issues = []
        
        for category in raw_results.get("categories", []):
            for check in category.get("checks", []):
                issue = {
                    "category": category["name"],
                    "check": check["name"],
                    "status": check["status"],
                    "detail": check.get("detail", ""),
                    "priority": check.get("priority", "medium"),
                    "impact": check.get("impact", "")
                }
                
                if check["status"] in ["fail", "warning"]:
                    if check.get("priority") == "critical":
                        critical_issues.append(issue)
                    elif check.get("priority") == "high":
                        high_priority_issues.append(issue)
                    else:
                        medium_priority_issues.append(issue)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(critical_issues, high_priority_issues)
        
        # Extract metrics
        metrics = self._extract_metrics(raw_results)
        
        return {
            "overall_score": raw_results.get("overall_score", 0),
            "category_scores": category_scores,
            "critical_issues": critical_issues[:10],  # Top 10 critical issues
            "high_priority_issues": high_priority_issues[:15],  # Top 15 high priority
            "medium_priority_issues": medium_priority_issues[:20],  # Top 20 medium priority
            "recommendations": recommendations,
            "metrics": metrics,
            "scan_timestamp": datetime.now().isoformat(),
            "url": raw_results.get("url", ""),
            "domain": raw_results.get("domain", "")
        }
    
    def _normalize_category_name(self, category_name: str) -> str:
        """Normalize category names to our standard format"""
        mapping = {
            "Infrastructure & Technical": "infrastructure",
            "Structured Data": "structured_data", 
            "Content Quality & Semantics": "content_quality",
            "Authority Signals": "authority_signals",
            "AI Model Registration": "ai_registration",
            "UX & Engagement": "ux_engagement"
        }
        return mapping.get(category_name, category_name.lower().replace(" ", "_"))
    
    def _generate_recommendations(self, critical: List, high: List) -> List[str]:
        """Generate actionable recommendations from issues"""
        recommendations = []
        
        # Critical issue recommendations
        if critical:
            recommendations.append(f"🚨 URGENT: Fix {len(critical)} critical issues immediately")
            
            # Group by category
            critical_by_category = {}
            for issue in critical:
                cat = issue["category"]
                if cat not in critical_by_category:
                    critical_by_category[cat] = []
                critical_by_category[cat].append(issue)
            
            for category, issues in critical_by_category.items():
                if len(issues) > 1:
                    recommendations.append(f"• {category}: Address {len(issues)} critical issues")
                else:
                    recommendations.append(f"• {category}: {issues[0]['check']}")
        
        # High priority recommendations
        if high:
            recommendations.append(f"⚠️ HIGH PRIORITY: {len(high)} issues need attention")
            
            # Focus on most impactful categories
            high_by_category = {}
            for issue in high:
                cat = issue["category"]
                if cat not in high_by_category:
                    high_by_category[cat] = []
                high_by_category[cat].append(issue)
            
            # Sort by number of issues
            sorted_categories = sorted(high_by_category.items(), key=lambda x: len(x[1]), reverse=True)
            
            for category, issues in sorted_categories[:3]:  # Top 3 categories
                recommendations.append(f"• {category}: {len(issues)} high-priority improvements")
        
        # Add general recommendations based on common issues
        all_issues = critical + high
        if any("schema" in issue["check"].lower() for issue in all_issues):
            recommendations.append("• Implement structured data markup (Organization, FAQ schemas)")
        
        if any("llms.txt" in issue["check"] for issue in all_issues):
            recommendations.append("• Create llms.txt file for AI model access")
        
        if any("perplexity" in issue["check"].lower() for issue in all_issues):
            recommendations.append("• Optimize content for AI readability (reduce perplexity)")
        
        return recommendations[:10]  # Limit to top 10 recommendations
    
    def _extract_metrics(self, raw_results: Dict) -> Dict:
        """Extract key metrics from scan results"""
        metrics = {
            "total_checks": 0,
            "passed_checks": 0,
            "failed_checks": 0,
            "warning_checks": 0,
            "categories_analyzed": len(raw_results.get("categories", [])),
            "scan_duration": "N/A"  # Could be added to existing scanner
        }
        
        for category in raw_results.get("categories", []):
            for check in category.get("checks", []):
                metrics["total_checks"] += 1
                if check["status"] == "pass":
                    metrics["passed_checks"] += 1
                elif check["status"] == "fail":
                    metrics["failed_checks"] += 1
                elif check["status"] == "warning":
                    metrics["warning_checks"] += 1
        
        # Calculate pass rate
        if metrics["total_checks"] > 0:
            metrics["pass_rate"] = round((metrics["passed_checks"] / metrics["total_checks"]) * 100, 2)
        else:
            metrics["pass_rate"] = 0
        
        return metrics
    
    def _create_mock_result(self, url: str) -> Dict:
        """Create mock result for demonstration"""
        return {
            "overall_score": 75,
            "category_scores": {
                "infrastructure": 80,
                "structured_data": 70,
                "content_quality": 75,
                "authority_signals": 65,
                "ai_registration": 60
            },
            "critical_issues": [
                {
                    "category": "Structured Data",
                    "check": "Missing Organization Schema",
                    "status": "fail",
                    "detail": "No Organization schema markup found",
                    "priority": "critical",
                    "impact": "AI models cannot identify your business entity"
                },
                {
                    "category": "AI Registration",
                    "check": "Missing llms.txt",
                    "status": "fail",
                    "detail": "llms.txt file not found",
                    "priority": "critical",
                    "impact": "AI models may not crawl your site"
                }
            ],
            "high_priority_issues": [
                {
                    "category": "Content Quality",
                    "check": "High Perplexity Score",
                    "status": "warning",
                    "detail": "Content complexity may reduce AI readability",
                    "priority": "high",
                    "impact": "AI models may struggle to understand your content"
                }
            ],
            "medium_priority_issues": [
                {
                    "category": "Infrastructure",
                    "check": "Missing Sitemap",
                    "status": "fail",
                    "detail": "No XML sitemap found",
                    "priority": "medium",
                    "impact": "AI crawlers may miss important pages"
                }
            ],
            "recommendations": [
                "🚨 URGENT: Add Organization schema markup to establish business entity",
                "🚨 URGENT: Create llms.txt file for AI model access",
                "⚠️ HIGH PRIORITY: Optimize content for AI readability",
                "• Implement structured data markup (Organization, FAQ schemas)",
                "• Create llms.txt file for AI model access"
            ],
            "metrics": {
                "total_checks": 25,
                "passed_checks": 18,
                "failed_checks": 4,
                "warning_checks": 3,
                "pass_rate": 72.0,
                "categories_analyzed": 5
            },
            "scan_timestamp": datetime.now().isoformat(),
            "url": url,
            "domain": url.replace("https://", "").replace("http://", "").split("/")[0]
        }
    
    def _create_error_result(self, error_message: str) -> Dict:
        """Create error result structure"""
        return {
            "overall_score": 0,
            "category_scores": {
                "infrastructure": 0,
                "structured_data": 0,
                "content_quality": 0,
                "authority_signals": 0,
                "ai_registration": 0
            },
            "critical_issues": [{
                "category": "Error",
                "check": "Scan Failed",
                "status": "fail",
                "detail": error_message,
                "priority": "critical",
                "impact": "Unable to complete technical analysis"
            }],
            "high_priority_issues": [],
            "medium_priority_issues": [],
            "recommendations": ["Fix the scan error and retry the analysis"],
            "metrics": {
                "total_checks": 0,
                "passed_checks": 0,
                "failed_checks": 1,
                "warning_checks": 0,
                "pass_rate": 0
            },
            "scan_timestamp": datetime.now().isoformat(),
            "error": error_message
        }
    
    def get_scan_summary(self, results: Dict) -> str:
        """Generate a human-readable summary of scan results"""
        if "error" in results:
            return f"❌ Scan failed: {results['error']}"
        
        score = results["overall_score"]
        critical_count = len(results["critical_issues"])
        high_count = len(results["high_priority_issues"])
        
        summary = f"📊 Technical GEO Score: {score}/100\n\n"
        
        if score >= 80:
            summary += "🟢 EXCELLENT - Your site is well-optimized for AI search"
        elif score >= 60:
            summary += "🟡 GOOD - Some improvements needed for better AI visibility"
        else:
            summary += "🔴 NEEDS WORK - Significant optimization required"
        
        summary += f"\n\n📋 Issues Found:\n"
        summary += f"• Critical: {critical_count}\n"
        summary += f"• High Priority: {high_count}\n"
        summary += f"• Medium Priority: {len(results['medium_priority_issues'])}\n"
        
        if results["recommendations"]:
            summary += f"\n💡 Top Recommendations:\n"
            for i, rec in enumerate(results["recommendations"][:3], 1):
                summary += f"{i}. {rec}\n"
        
        return summary