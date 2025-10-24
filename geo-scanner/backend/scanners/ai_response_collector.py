"""
AI Response Collector
Handles API calls to ChatGPT, Claude, and Perplexity with rate limiting and error handling
"""
import os
import asyncio
import time
import logging
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import aiohttp
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AIResponseCollector:
    def __init__(self, openai_key: str = None, anthropic_key: str = None, perplexity_key: str = None):
        """Initialize API clients with rate limiting"""
        self.openai_key = openai_key or os.getenv("OPENAI_API_KEY")
        self.anthropic_key = anthropic_key or os.getenv("ANTHROPIC_API_KEY")
        self.perplexity_key = perplexity_key or os.getenv("PERPLEXITY_API_KEY")
        
        # Rate limiting tracking
        self.rate_limits = {
            "openai": {"requests": [], "max_per_minute": 10},
            "anthropic": {"requests": [], "max_per_minute": 10},
            "perplexity": {"requests": [], "max_per_minute": 10}
        }
        
        # Request timeout
        self.timeout = 30
        
        # Retry configuration
        self.max_retries = 3
        self.base_delay = 1
    
    async def query_chatgpt(self, prompt: str) -> str:
        """Query ChatGPT using OpenAI API"""
        try:
            await self._check_rate_limit("openai")
            
            headers = {
                "Authorization": f"Bearer {self.openai_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "gpt-4o",
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": 1000,
                "temperature": 0.7
            }
            
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.timeout)) as session:
                async with session.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers=headers,
                    json=data
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        self._record_request("openai")
                        return result["choices"][0]["message"]["content"]
                    else:
                        error_text = await response.text()
                        raise Exception(f"OpenAI API error {response.status}: {error_text}")
                        
        except Exception as e:
            logger.error(f"ChatGPT query failed: {str(e)}")
            return f"Error querying ChatGPT: {str(e)}"
    
    async def query_claude(self, prompt: str) -> str:
        """Query Claude using Anthropic API"""
        try:
            await self._check_rate_limit("anthropic")
            
            headers = {
                "x-api-key": self.anthropic_key,
                "Content-Type": "application/json",
                "anthropic-version": "2023-06-01"
            }
            
            data = {
                "model": "claude-sonnet-4-20250514",
                "max_tokens": 1000,
                "messages": [{"role": "user", "content": prompt}]
            }
            
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.timeout)) as session:
                async with session.post(
                    "https://api.anthropic.com/v1/messages",
                    headers=headers,
                    json=data
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        self._record_request("anthropic")
                        return result["content"][0]["text"]
                    else:
                        error_text = await response.text()
                        raise Exception(f"Anthropic API error {response.status}: {error_text}")
                        
        except Exception as e:
            logger.error(f"Claude query failed: {str(e)}")
            return f"Error querying Claude: {str(e)}"
    
    async def query_perplexity(self, prompt: str) -> str:
        """Query Perplexity API"""
        try:
            await self._check_rate_limit("perplexity")
            
            headers = {
                "Authorization": f"Bearer {self.perplexity_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "sonar-pro",
                "messages": [{"role": "user", "content": prompt}]
            }
            
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=self.timeout)) as session:
                async with session.post(
                    "https://api.perplexity.ai/chat/completions",
                    headers=headers,
                    json=data
                ) as response:
                    if response.status == 200:
                        result = await response.json()
                        self._record_request("perplexity")
                        return result["choices"][0]["message"]["content"]
                    else:
                        error_text = await response.text()
                        raise Exception(f"Perplexity API error {response.status}: {error_text}")
                        
        except Exception as e:
            logger.error(f"Perplexity query failed: {str(e)}")
            return f"Error querying Perplexity: {str(e)}"
    
    async def test_all_models(self, prompt: str) -> Dict[str, str]:
        """Query all 3 AI models with same prompt"""
        try:
            # Run all queries in parallel
            tasks = [
                self._retry_with_backoff(self.query_chatgpt, prompt),
                self._retry_with_backoff(self.query_claude, prompt),
                self._retry_with_backoff(self.query_perplexity, prompt)
            ]
            
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            return {
                "chatgpt": results[0] if not isinstance(results[0], Exception) else str(results[0]),
                "claude": results[1] if not isinstance(results[1], Exception) else str(results[1]),
                "perplexity": results[2] if not isinstance(results[2], Exception) else str(results[2])
            }
            
        except Exception as e:
            logger.error(f"Error in test_all_models: {str(e)}")
            return {
                "chatgpt": f"Error: {str(e)}",
                "claude": f"Error: {str(e)}",
                "perplexity": f"Error: {str(e)}"
            }
    
    async def batch_test(self, prompts: List[str]) -> List[Dict]:
        """Run all prompts across all models with rate limiting"""
        results = []
        
        for i, prompt in enumerate(prompts):
            logger.info(f"Processing prompt {i+1}/{len(prompts)}")
            
            try:
                # Test all models for this prompt
                model_results = await self.test_all_models(prompt)
                
                result = {
                    "prompt": prompt,
                    "timestamp": datetime.now().isoformat(),
                    "results": model_results,
                    "success": all(not str(v).startswith("Error") for v in model_results.values())
                }
                
                results.append(result)
                
                # Add delay between prompts to respect rate limits
                if i < len(prompts) - 1:
                    await asyncio.sleep(2)
                    
            except Exception as e:
                logger.error(f"Error processing prompt {i+1}: {str(e)}")
                results.append({
                    "prompt": prompt,
                    "timestamp": datetime.now().isoformat(),
                    "results": {"error": str(e)},
                    "success": False
                })
        
        return results
    
    async def _retry_with_backoff(self, func, *args, **kwargs):
        """Retry function with exponential backoff"""
        for attempt in range(self.max_retries):
            try:
                return await func(*args, **kwargs)
            except Exception as e:
                if attempt == self.max_retries - 1:
                    raise e
                
                delay = self.base_delay * (2 ** attempt)
                logger.warning(f"Attempt {attempt + 1} failed, retrying in {delay}s: {str(e)}")
                await asyncio.sleep(delay)
    
    async def _check_rate_limit(self, api_name: str):
        """Check and enforce rate limits"""
        now = datetime.now()
        minute_ago = now - timedelta(minutes=1)
        
        # Clean old requests
        self.rate_limits[api_name]["requests"] = [
            req_time for req_time in self.rate_limits[api_name]["requests"]
            if req_time > minute_ago
        ]
        
        # Check if we're at the limit
        if len(self.rate_limits[api_name]["requests"]) >= self.rate_limits[api_name]["max_per_minute"]:
            # Calculate wait time
            oldest_request = min(self.rate_limits[api_name]["requests"])
            wait_time = (oldest_request + timedelta(minutes=1) - now).total_seconds()
            
            if wait_time > 0:
                logger.info(f"Rate limit reached for {api_name}, waiting {wait_time:.1f}s")
                await asyncio.sleep(wait_time)
    
    def _record_request(self, api_name: str):
        """Record a successful request for rate limiting"""
        self.rate_limits[api_name]["requests"].append(datetime.now())
    
    async def collect_all_responses(self, prompts: List[str]) -> Dict[str, List[Dict]]:
        """Collect responses from all models for all prompts"""
        try:
            logger.info(f"Starting batch collection for {len(prompts)} prompts")
            
            # Run batch test
            batch_results = await self.batch_test(prompts)
            
            # Organize results by model
            organized_results = {
                "chatgpt": [],
                "claude": [],
                "perplexity": []
            }
            
            for result in batch_results:
                if result["success"]:
                    for model, response in result["results"].items():
                        organized_results[model].append({
                            "prompt": result["prompt"],
                            "response": response,
                            "timestamp": result["timestamp"]
                        })
            
            logger.info("Batch collection completed")
            return organized_results
            
        except Exception as e:
            logger.error(f"Error in collect_all_responses: {str(e)}")
            return {
                "chatgpt": [],
                "claude": [],
                "perplexity": []
            }
    
    def get_rate_limit_status(self) -> Dict[str, Dict]:
        """Get current rate limit status for all APIs"""
        now = datetime.now()
        minute_ago = now - timedelta(minutes=1)
        
        status = {}
        for api_name, limits in self.rate_limits.items():
            # Clean old requests
            recent_requests = [
                req_time for req_time in limits["requests"]
                if req_time > minute_ago
            ]
            limits["requests"] = recent_requests
            
            status[api_name] = {
                "requests_in_last_minute": len(recent_requests),
                "max_per_minute": limits["max_per_minute"],
                "remaining": limits["max_per_minute"] - len(recent_requests)
            }
        
        return status