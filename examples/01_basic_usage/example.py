#!/usr/bin/env python3
"""
Basic Usage Example - Example-Driven Development

This example shows how we WANT to use the database library.
This is written BEFORE the implementation exists.
"""
import asyncio
import os
from typing import Optional

# This is how we want the API to look like
# from database_lib import create_engine, create_session
# from database_lib.models import Project


async def basic_usage_example():
    """
    Example of basic database operations we want to support.
    
    This defines the API we want to implement:
    - Simple engine and session creation
    - Clean async context managers
    - Intuitive model usage
    - Proper resource cleanup
    """
    
    # Database URL from environment
    database_url = os.getenv(
        "DATABASE_URL", 
        "postgresql+asyncpg://user:pass@localhost/example_db"
    )
    
    print("🎯 Example: Basic Database Usage")
    print(f"📡 Connecting to: {database_url}")
    
    # This is how we want to create and use the engine
    # engine = create_engine(database_url, echo=True)
    
    # This is how we want to use sessions
    # async with create_session(engine) as session:
    #     # Create a new project
    #     project = Project(
    #         name="My Awesome Project",
    #         description="A project created from an example",
    #         project_idea="Build something amazing with async Python",
    #         architecture={"framework": "FastAPI", "database": "PostgreSQL"},
    #         status="draft"
    #     )
    #     
    #     # Save to database
    #     session.add(project)
    #     await session.commit()
    #     
    #     print(f"✅ Created project: {project.name} (ID: {project.id})")
    #     
    #     # Query projects
    #     result = await session.execute(
    #         select(Project).where(Project.status == "draft")
    #     )
    #     projects = result.scalars().all()
    #     
    #     print(f"📋 Found {len(projects)} draft projects")
    #     for p in projects:
    #         print(f"   - {p.name}: {p.description}")
    
    # For now, just print what we want to do
    print("🚧 This example defines the API we want to implement")
    print("📝 Next steps:")
    print("   1. Write tests based on this example")
    print("   2. Implement the engine and session modules")
    print("   3. Implement the Project model")
    print("   4. Make this example actually work!")


async def error_handling_example():
    """
    Example of error handling patterns we want to support.
    """
    print("\n🛡️ Example: Error Handling")
    
    # This is how we want error handling to work
    # try:
    #     async with create_session(engine) as session:
    #         # Simulate a database error
    #         project = Project(name="")  # Invalid: empty name
    #         session.add(project)
    #         await session.commit()
    # except ValidationError as e:
    #     print(f"❌ Validation error: {e}")
    # except DatabaseError as e:
    #     print(f"💥 Database error: {e}")
    # except Exception as e:
    #     print(f"🚨 Unexpected error: {e}")
    
    print("🚧 Error handling patterns to implement:")
    print("   - Model validation errors")
    print("   - Database connection errors")
    print("   - Transaction rollback on errors")
    print("   - Proper resource cleanup")


async def main():
    """
    Main example runner.
    
    This shows the complete usage pattern we want to achieve.
    """
    print("🚀 Database Library - Basic Usage Examples")
    print("=" * 50)
    
    await basic_usage_example()
    await error_handling_example()
    
    print("\n✨ Example completed!")
    print("💡 These examples drive our implementation")


if __name__ == "__main__":
    # Use uvloop for better performance (when available)
    try:
        import uvloop
        uvloop.install()
        print("🚄 Using uvloop for enhanced performance")
    except ImportError:
        print("⚡ Using standard asyncio (uvloop not available)")
    
    asyncio.run(main())