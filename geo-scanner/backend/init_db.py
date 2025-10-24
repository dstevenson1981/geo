"""
Database Initialization Script
Creates all necessary database tables
"""
import asyncio
import sys
import os

# Add the backend directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models import init_db, Base, engine

async def initialize_database():
    """Initialize the database with all tables"""
    print("🗄️  INITIALIZING DATABASE")
    print("=" * 50)
    
    try:
        # Create all tables
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        
        print("✅ Database initialized successfully")
        print()
        print("📊 Tables created:")
        print("  • scans - Scan tracking")
        print("  • scan_results - Results storage")
        print("  • email_logs - Email delivery logs")
        print()
        print("✅ Database ready for use!")
        
        return True
        
    except Exception as e:
        print(f"❌ Database initialization failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    result = asyncio.run(initialize_database())
    sys.exit(0 if result else 1)


