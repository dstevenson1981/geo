"""
Response Parser - Analyzes AI model responses for brand mentions and citations
Determines share of voice, positioning, sentiment, and competitive analysis
"""
import re
import os
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse
from openai import OpenAI
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), '.env'))

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ResponseParser:
    """Parses AI model responses to analyze brand mentions, citations, and competitive positioning"""
    
    def __init__(self, brand_name: str, competitors: List[str] = None):
        """
        Initialize parser with brand and competitor information
        
        Args:
            brand_name: The company/brand name to search for
            competitors: List of competitor names to track
        """
        self.brand_name = brand_name.strip()
        self.competitors = [c.strip() for c in (competitors or [])]
        
        # Normalize names for matching
        self.brand_normalized = self._normalize_name(brand_name)
        self.competitors_normalized = {
            self._normalize_name(comp): comp 
            for comp in self.competitors
        }
        
        # Initialize OpenAI for sentiment analysis
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        logger.info(f"Initialized ResponseParser for brand: {self.brand_name}")
        if self.competitors:
            logger.info(f"Tracking {len(self.competitors)} competitors")
    
    def parse_response(self, response_text: str, model_name: str, prompt: str = "") -> Dict:
        """
        Parse an AI model response to extract brand mentions, positioning, and sentiment
        
        Args:
            response_text: The AI model's response text
            model_name: Name of the model (chatgpt, claude, perplexity)
            prompt: The original prompt/query
            
        Returns:
            Dictionary with detailed analysis
        """
        logger.info(f"Parsing response from {model_name} ({len(response_text)} chars)")
        
        result = {
            "model": model_name,
            "prompt": prompt,
            "response_length": len(response_text),
            "brand_mentioned": False,
            "brand_position": None,
            "brand_rank": None,  # If in a numbered list
            "brand_cited": False,
            "brand_url": None,
            "brand_context": [],
            "competitors_mentioned": [],
            "competitor_positions": {},
            "competitor_ranks": {},
            "total_companies_mentioned": 0,
            "sentiment": "neutral",
            "sentiment_confidence": 0.0
        }
        
        # Find all company mentions with positions
        mentions = self._find_all_mentions(response_text)
        
        # Check for brand
        brand_mentions = [m for m in mentions if m['is_brand']]
        if brand_mentions:
            result["brand_mentioned"] = True
            result["brand_position"] = brand_mentions[0]['position']
            result["brand_rank"] = brand_mentions[0].get('rank')
            result["brand_context"] = [m['context'] for m in brand_mentions]
            
            # Check for citations/URLs
            brand_url = self._extract_brand_url(response_text, brand_mentions[0])
            if brand_url:
                result["brand_cited"] = True
                result["brand_url"] = brand_url
        
        # Check for competitors
        competitor_mentions = [m for m in mentions if not m['is_brand']]
        result["competitors_mentioned"] = [m['name'] for m in competitor_mentions]
        result["competitor_positions"] = {m['name']: m['position'] for m in competitor_mentions}
        result["competitor_ranks"] = {
            m['name']: m.get('rank') 
            for m in competitor_mentions 
            if m.get('rank')
        }
        
        # Total companies mentioned (brand + competitors)
        result["total_companies_mentioned"] = len(mentions)
        
        # Sentiment analysis (only if brand mentioned)
        if result["brand_mentioned"]:
            sentiment, confidence = self._analyze_sentiment(response_text, result["brand_context"])
            result["sentiment"] = sentiment
            result["sentiment_confidence"] = confidence
        
        logger.info(f"Parse complete - Brand mentioned: {result['brand_mentioned']}, "
                   f"Position: {result['brand_position']}, "
                   f"Competitors: {len(result['competitors_mentioned'])}")
        
        return result
    
    def _find_all_mentions(self, text: str) -> List[Dict]:
        """
        Find all mentions of brand and competitors with their positions
        """
        mentions = []
        
        # Split into sentences for context
        sentences = self._split_into_sentences(text)
        
        # Also keep full text for rank detection
        # Check each sentence
        position = 0
        for i, sentence in enumerate(sentences):
            # Check for brand
            if self._is_mentioned(sentence, self.brand_name, self.brand_normalized):
                position += 1
                # Pass more context for rank detection (previous + current + next sentence)
                context_for_rank = ' '.join(sentences[max(0, i-1):min(len(sentences), i+2)])
                rank = self._extract_rank(context_for_rank, self.brand_name)
                mentions.append({
                    'name': self.brand_name,
                    'is_brand': True,
                    'position': position,
                    'rank': rank,
                    'sentence_index': i,
                    'context': sentence.strip()
                })
            
            # Check for competitors
            for normalized_name, original_name in self.competitors_normalized.items():
                if self._is_mentioned(sentence, original_name, normalized_name):
                    position += 1
                    # Pass more context for rank detection
                    context_for_rank = ' '.join(sentences[max(0, i-1):min(len(sentences), i+2)])
                    rank = self._extract_rank(context_for_rank, original_name)
                    mentions.append({
                        'name': original_name,
                        'is_brand': False,
                        'position': position,
                        'rank': rank,
                        'sentence_index': i,
                        'context': sentence.strip()
                    })
        
        # Sort by position
        mentions.sort(key=lambda x: x['position'])
        
        return mentions
    
    def _is_mentioned(self, text: str, original_name: str, normalized_name: str) -> bool:
        """
        Check if a company name is mentioned in text (case-insensitive, fuzzy)
        """
        text_lower = text.lower()
        
        # Exact match
        if normalized_name in text_lower:
            return True
        
        # Fuzzy match - check for variations
        # e.g., "Agile36" vs "Agile 36" vs "Agile-36"
        name_variations = [
            normalized_name,
            normalized_name.replace(' ', ''),
            normalized_name.replace(' ', '-'),
            normalized_name.replace('-', ' '),
            original_name.lower()
        ]
        
        for variation in name_variations:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(variation) + r'\b'
            if re.search(pattern, text_lower, re.IGNORECASE):
                return True
        
        return False
    
    def _extract_rank(self, sentence: str, company_name: str) -> Optional[int]:
        """
        Extract numerical rank if company is in a numbered list
        e.g., "1. Agile36" -> rank = 1
        """
        # Look for patterns like "1.", "1)", "#1", "Number 1:", etc.
        # Match patterns at start of line or after whitespace
        patterns = [
            r'(?:^|\n)\s*(\d+)\.\s*\**',  # "1. " at start
            r'(?:^|\n)\s*(\d+)\)\s*\**',  # "1) " at start
            r'#(\d+)[:\s-]+',  # "#1: " or "#1 "
            r'(?:Number|No\.?)\s*(\d+)[:\s]+',  # "Number 1: "
        ]
        
        for pattern in patterns:
            # Check if pattern exists near the company name (within 50 chars before)
            # Find company name position
            comp_pattern = r'\b' + re.escape(company_name) + r'\b'
            comp_match = re.search(comp_pattern, sentence, re.IGNORECASE)
            
            if comp_match:
                # Look for number pattern before company name
                text_before = sentence[:comp_match.start()]
                rank_match = re.search(pattern, text_before[-50:] if len(text_before) > 50 else text_before, re.IGNORECASE | re.MULTILINE)
                
                if rank_match:
                    try:
                        return int(rank_match.group(1))
                    except (ValueError, IndexError):
                        pass
        
        return None
    
    def _extract_brand_url(self, text: str, brand_mention: Dict) -> Optional[str]:
        """
        Extract URL/citation for the brand
        """
        # Look for URLs near the brand mention
        sentence = brand_mention['context']
        
        # Extract URLs from the sentence
        url_pattern = r'https?://[^\s\)]+'
        urls = re.findall(url_pattern, sentence)
        
        if urls:
            return urls[0]
        
        # Also check markdown links like [text](url)
        markdown_pattern = r'\[([^\]]+)\]\((https?://[^\)]+)\)'
        markdown_matches = re.findall(markdown_pattern, sentence)
        
        if markdown_matches:
            return markdown_matches[0][1]
        
        # Check if there's a URL in nearby sentences
        # (within 2 sentences before or after)
        return None
    
    def _split_into_sentences(self, text: str) -> List[str]:
        """
        Split text into sentences
        """
        # Simple sentence splitting
        sentences = re.split(r'(?<=[.!?])\s+', text)
        return [s.strip() for s in sentences if s.strip()]
    
    def _normalize_name(self, name: str) -> str:
        """
        Normalize company name for matching
        """
        # Convert to lowercase and remove special chars
        normalized = name.lower()
        normalized = re.sub(r'[^\w\s-]', '', normalized)
        normalized = re.sub(r'\s+', ' ', normalized).strip()
        return normalized
    
    def _analyze_sentiment(self, response_text: str, brand_contexts: List[str]) -> Tuple[str, float]:
        """
        Analyze sentiment of the AI response towards the brand
        
        Returns:
            Tuple of (sentiment, confidence_score)
        """
        try:
            # Combine brand contexts
            context = ' '.join(brand_contexts[:3])  # Use first 3 mentions
            
            response = self.openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{
                    "role": "system",
                    "content": "You are a sentiment analysis expert. Analyze the sentiment towards a specific brand in AI responses."
                }, {
                    "role": "user",
                    "content": f"""Analyze the sentiment of this AI response towards '{self.brand_name}'.

Context where brand is mentioned:
{context}

Return your analysis in this exact format:
Sentiment: [positive/neutral/negative]
Confidence: [0.0-1.0]

Only use these exact sentiment values: positive, neutral, or negative."""
                }],
                max_tokens=50,
                temperature=0.2
            )
            
            result = response.choices[0].message.content.strip()
            
            # Parse the response
            sentiment_match = re.search(r'Sentiment:\s*(positive|neutral|negative)', result, re.IGNORECASE)
            confidence_match = re.search(r'Confidence:\s*([0-9.]+)', result)
            
            sentiment = sentiment_match.group(1).lower() if sentiment_match else "neutral"
            confidence = float(confidence_match.group(1)) if confidence_match else 0.5
            
            return sentiment, confidence
            
        except Exception as e:
            logger.error(f"Sentiment analysis failed: {e}")
            return "neutral", 0.0
    
    def calculate_share_of_voice(self, all_results: List[Dict]) -> Dict:
        """
        Calculate share of voice metrics across all results
        
        Args:
            all_results: List of parse_response results
            
        Returns:
            Dictionary with SOV metrics
        """
        logger.info(f"Calculating share of voice from {len(all_results)} results")
        
        if not all_results:
            return self._empty_sov_result()
        
        # Overall metrics
        total_prompts = len(all_results)
        brand_mentions = sum(1 for r in all_results if r['brand_mentioned'])
        total_mentions = sum(r['total_companies_mentioned'] for r in all_results)
        
        overall_mention_rate = (brand_mentions / total_prompts * 100) if total_prompts > 0 else 0.0
        share_of_voice = (brand_mentions / total_mentions * 100) if total_mentions > 0 else 0.0
        
        # By model
        by_model = {}
        for model in ['chatgpt', 'claude', 'perplexity']:
            model_results = [r for r in all_results if r['model'].lower() == model]
            if model_results:
                model_mentions = sum(1 for r in model_results if r['brand_mentioned'])
                model_total = len(model_results)
                by_model[model] = (model_mentions / model_total * 100) if model_total > 0 else 0.0
            else:
                by_model[model] = 0.0
        
        # Competitor SOV
        competitor_sov = {}
        for competitor in self.competitors:
            comp_mentions = sum(
                1 for r in all_results 
                if competitor in r['competitors_mentioned']
            )
            competitor_sov[competitor] = (comp_mentions / total_mentions * 100) if total_mentions > 0 else 0.0
        
        # Average position when mentioned
        positions = [r['brand_position'] for r in all_results if r['brand_position'] is not None]
        avg_position = sum(positions) / len(positions) if positions else None
        
        # Citation rate
        citations = sum(1 for r in all_results if r['brand_cited'])
        citation_rate = (citations / brand_mentions * 100) if brand_mentions > 0 else 0.0
        
        # Ranking metrics (when in numbered lists)
        ranks = [r['brand_rank'] for r in all_results if r['brand_rank'] is not None]
        avg_rank = sum(ranks) / len(ranks) if ranks else None
        times_ranked_first = sum(1 for r in ranks if r == 1)
        times_in_top_3 = sum(1 for r in ranks if r <= 3)
        
        # Sentiment distribution
        sentiments = [r['sentiment'] for r in all_results if r['brand_mentioned']]
        sentiment_dist = {
            'positive': sum(1 for s in sentiments if s == 'positive'),
            'neutral': sum(1 for s in sentiments if s == 'neutral'),
            'negative': sum(1 for s in sentiments if s == 'negative')
        }
        
        result = {
            "overall_mention_rate": round(overall_mention_rate, 2),
            "share_of_voice": round(share_of_voice, 2),
            "brand_mentions": brand_mentions,
            "total_prompts": total_prompts,
            "total_company_mentions": total_mentions,
            "by_model": {k: round(v, 2) for k, v in by_model.items()},
            "competitor_sov": {k: round(v, 2) for k, v in competitor_sov.items()},
            "average_position": round(avg_position, 2) if avg_position else None,
            "citation_rate": round(citation_rate, 2),
            "ranking_metrics": {
                "average_rank": round(avg_rank, 2) if avg_rank else None,
                "times_ranked_first": times_ranked_first,
                "times_in_top_3": times_in_top_3,
                "total_ranked_appearances": len(ranks)
            },
            "sentiment_distribution": sentiment_dist,
            "dominant_sentiment": max(sentiment_dist, key=sentiment_dist.get) if sentiments else "neutral"
        }
        
        logger.info(f"SOV calculation complete - Brand mentioned in {brand_mentions}/{total_prompts} prompts "
                   f"({overall_mention_rate:.1f}%)")
        
        return result
    
    def _empty_sov_result(self) -> Dict:
        """Return empty SOV result structure"""
        return {
            "overall_mention_rate": 0.0,
            "share_of_voice": 0.0,
            "brand_mentions": 0,
            "total_prompts": 0,
            "total_company_mentions": 0,
            "by_model": {"chatgpt": 0.0, "claude": 0.0, "perplexity": 0.0},
            "competitor_sov": {},
            "average_position": None,
            "citation_rate": 0.0,
            "ranking_metrics": {
                "average_rank": None,
                "times_ranked_first": 0,
                "times_in_top_3": 0,
                "total_ranked_appearances": 0
            },
            "sentiment_distribution": {"positive": 0, "neutral": 0, "negative": 0},
            "dominant_sentiment": "neutral"
        }
    
    def generate_report(self, sov_metrics: Dict) -> str:
        """
        Generate a human-readable report from SOV metrics
        """
        report = []
        report.append("=" * 80)
        report.append("AI VISIBILITY REPORT")
        report.append("=" * 80)
        report.append("")
        
        # Overall metrics
        report.append(f"Brand: {self.brand_name}")
        report.append(f"Total Prompts Tested: {sov_metrics['total_prompts']}")
        report.append(f"Brand Mention Rate: {sov_metrics['overall_mention_rate']}%")
        report.append(f"Share of Voice: {sov_metrics['share_of_voice']}%")
        report.append("")
        
        # By model
        report.append("Performance by AI Model:")
        for model, rate in sov_metrics['by_model'].items():
            report.append(f"  • {model.upper()}: {rate}%")
        report.append("")
        
        # Position metrics
        if sov_metrics['average_position']:
            report.append(f"Average Position: #{sov_metrics['average_position']}")
        report.append(f"Citation Rate: {sov_metrics['citation_rate']}%")
        report.append("")
        
        # Ranking
        if sov_metrics['ranking_metrics']['average_rank']:
            rm = sov_metrics['ranking_metrics']
            report.append("Ranking Metrics:")
            report.append(f"  • Average Rank: #{rm['average_rank']}")
            report.append(f"  • Times Ranked #1: {rm['times_ranked_first']}")
            report.append(f"  • Times in Top 3: {rm['times_in_top_3']}")
            report.append("")
        
        # Sentiment
        report.append("Sentiment Analysis:")
        report.append(f"  • Dominant Sentiment: {sov_metrics['dominant_sentiment'].upper()}")
        sd = sov_metrics['sentiment_distribution']
        report.append(f"  • Positive: {sd['positive']} | Neutral: {sd['neutral']} | Negative: {sd['negative']}")
        report.append("")
        
        # Competitors
        if sov_metrics['competitor_sov']:
            report.append("Competitor Share of Voice:")
            sorted_competitors = sorted(
                sov_metrics['competitor_sov'].items(),
                key=lambda x: x[1],
                reverse=True
            )
            for comp, sov in sorted_competitors:
                report.append(f"  • {comp}: {sov}%")
        
        report.append("=" * 80)
        
        return "\n".join(report)
