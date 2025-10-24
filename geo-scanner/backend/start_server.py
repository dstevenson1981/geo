#!/usr/bin/env python3
"""
GEO Scanner Server Startup Script
Starts the FastAPI server with proper configuration
"""
import os
import sys
import uvicorn
from pathlib import Path

# Add the backend directory to Python path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

def main():
    """Start the GEO Scanner server"""
    print("🚀 Starting GEO Scanner Server...")
    print("=" * 50)
    print("📊 Backend: http://localhost:8000")
    print("📖 API Docs: http://localhost:8000/docs")
    print("🔍 Health Check: http://localhost:8000/api/health")
    print("=" * 50)
    
    try:
        uvicorn.run(
            "api.main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="info",
            access_log=True
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Server startup failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()

