"""
Rate Limiter - Prevent abuse and ensure fair usage
Implements email-based rate limiting for scans
"""
import time
from collections import defaultdict
from datetime import datetime, timedelta
from typing import Dict, Optional
import logging

logger = logging.getLogger(__name__)


class RateLimiter:
    """
    Rate limiter for scan requests
    Limits scans per email address per day
    """
    
    def __init__(self, max_scans_per_day: int = 10):
        self.max_scans_per_day = max_scans_per_day
        self.scan_counts: Dict[str, list] = defaultdict(list)
        self.cleanup_interval = 3600  # Cleanup every hour
        self.last_cleanup = time.time()
    
    def _cleanup_old_entries(self):
        """Remove entries older than 24 hours"""
        current_time = time.time()
        
        if current_time - self.last_cleanup < self.cleanup_interval:
            return
        
        cutoff_time = datetime.now() - timedelta(days=1)
        
        for email in list(self.scan_counts.keys()):
            self.scan_counts[email] = [
                timestamp for timestamp in self.scan_counts[email]
                if timestamp > cutoff_time
            ]
            
            # Remove email if no recent scans
            if not self.scan_counts[email]:
                del self.scan_counts[email]
        
        self.last_cleanup = current_time
        logger.info(f"Rate limiter cleanup completed. Tracking {len(self.scan_counts)} emails")
    
    def check_rate_limit(self, email: str) -> tuple[bool, Optional[str]]:
        """
        Check if email has exceeded rate limit
        
        Args:
            email: Email address to check
            
        Returns:
            (allowed: bool, message: Optional[str])
        """
        self._cleanup_old_entries()
        
        # Get scans in last 24 hours
        cutoff_time = datetime.now() - timedelta(days=1)
        recent_scans = [
            timestamp for timestamp in self.scan_counts[email]
            if timestamp > cutoff_time
        ]
        
        if len(recent_scans) >= self.max_scans_per_day:
            logger.warning(f"Rate limit exceeded for {email}: {len(recent_scans)} scans in 24h")
            return False, f"Rate limit exceeded. Maximum {self.max_scans_per_day} scans per day. Please try again tomorrow."
        
        return True, None
    
    def record_scan(self, email: str):
        """Record a scan for an email address"""
        self.scan_counts[email].append(datetime.now())
        logger.info(f"Scan recorded for {email}. Total in 24h: {len(self.scan_counts[email])}")
    
    def get_remaining_scans(self, email: str) -> int:
        """Get remaining scans for an email"""
        cutoff_time = datetime.now() - timedelta(days=1)
        recent_scans = [
            timestamp for timestamp in self.scan_counts[email]
            if timestamp > cutoff_time
        ]
        return max(0, self.max_scans_per_day - len(recent_scans))


# Global rate limiter instance
rate_limiter = RateLimiter(max_scans_per_day=10)


