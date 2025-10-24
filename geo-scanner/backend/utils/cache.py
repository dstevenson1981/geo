"""
Cache Manager - Cache AI responses to reduce API costs
Implements TTL-based caching for AI model responses
"""
import time
import hashlib
import json
from collections import defaultdict
from typing import Dict, Optional, Any
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


class CacheManager:
    """
    Simple in-memory cache with TTL for AI responses
    Reduces API costs by caching common prompts
    """
    
    def __init__(self, default_ttl: int = 3600):
        """
        Initialize cache manager
        
        Args:
            default_ttl: Time-to-live in seconds (default: 1 hour)
        """
        self.default_ttl = default_ttl
        self.cache: Dict[str, Dict[str, Any]] = {}
        self.cleanup_interval = 300  # Cleanup every 5 minutes
        self.last_cleanup = time.time()
        logger.info(f"Cache initialized with {default_ttl}s TTL")
    
    def _generate_cache_key(self, prompt: str, model: str) -> str:
        """Generate cache key from prompt and model"""
        key_string = f"{model}:{prompt}"
        return hashlib.md5(key_string.encode()).hexdigest()
    
    def _cleanup_expired(self):
        """Remove expired cache entries"""
        current_time = time.time()
        
        if current_time - self.last_cleanup < self.cleanup_interval:
            return
        
        expired_keys = []
        for key, entry in self.cache.items():
            if current_time > entry['expires_at']:
                expired_keys.append(key)
        
        for key in expired_keys:
            del self.cache[key]
        
        self.last_cleanup = current_time
        
        if expired_keys:
            logger.info(f"Cache cleanup: removed {len(expired_keys)} expired entries")
    
    def get(self, prompt: str, model: str) -> Optional[str]:
        """
        Get cached response for prompt and model
        
        Args:
            prompt: Search prompt
            model: AI model name
            
        Returns:
            Cached response or None if not found/expired
        """
        self._cleanup_expired()
        
        cache_key = self._generate_cache_key(prompt, model)
        
        if cache_key in self.cache:
            entry = self.cache[cache_key]
            
            if time.time() < entry['expires_at']:
                logger.info(f"Cache HIT: {model} - {prompt[:50]}...")
                return entry['response']
            else:
                # Expired entry
                del self.cache[cache_key]
                logger.info(f"Cache EXPIRED: {model} - {prompt[:50]}...")
        
        logger.info(f"Cache MISS: {model} - {prompt[:50]}...")
        return None
    
    def set(self, prompt: str, model: str, response: str, ttl: Optional[int] = None):
        """
        Cache a response
        
        Args:
            prompt: Search prompt
            model: AI model name
            response: AI response to cache
            ttl: Time-to-live in seconds (optional, uses default if not provided)
        """
        cache_key = self._generate_cache_key(prompt, model)
        ttl = ttl or self.default_ttl
        
        self.cache[cache_key] = {
            'prompt': prompt,
            'model': model,
            'response': response,
            'cached_at': time.time(),
            'expires_at': time.time() + ttl
        }
        
        logger.info(f"Cache SET: {model} - {prompt[:50]}... (TTL: {ttl}s)")
    
    def clear(self):
        """Clear all cache entries"""
        count = len(self.cache)
        self.cache.clear()
        logger.info(f"Cache cleared: {count} entries removed")
    
    def get_stats(self) -> Dict:
        """Get cache statistics"""
        total_entries = len(self.cache)
        
        # Count by model
        by_model = defaultdict(int)
        for entry in self.cache.values():
            by_model[entry['model']] += 1
        
        return {
            'total_entries': total_entries,
            'by_model': dict(by_model),
            'oldest_entry': min(
                (entry['cached_at'] for entry in self.cache.values()),
                default=None
            )
        }


# Global cache instance
ai_response_cache = CacheManager(default_ttl=3600)  # 1 hour TTL

