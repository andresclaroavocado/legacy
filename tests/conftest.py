"""
Pytest configuration and shared fixtures for parallel testing with real databases.

This file sets up:
1. Real PostgreSQL databases using testcontainers
2. Parallel test execution support
3. Database isolation between tests
4. Async test support
5. Factory fixtures for test data
"""
import asyncio
import os
import pytest
import pytest_asyncio
from typing import AsyncGenerator, Generator
from testcontainers.postgres import PostgresContainer

# Import our library components (will be implemented)
# from database_lib.engine import create_engine
# from database_lib.session import create_session
# from database_lib.models import Base


@pytest.fixture(scope="session")
def event_loop() -> Generator[asyncio.AbstractEventLoop, None, None]:
    """
    Create an instance of the default event loop for the test session.
    Required for session-scoped async fixtures.
    """
    try:
        import uvloop
        asyncio.set_event_loop_policy(uvloop.EventLoopPolicy())
    except ImportError:
        pass  # Fall back to default asyncio
    
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
def postgres_container() -> Generator[PostgresContainer, None, None]:
    """
    Create a PostgreSQL container for the entire test session.
    This container is shared across all tests for performance.
    """
    with PostgresContainer(
        "postgres:15-alpine",
        username="test_user",
        password="test_password", 
        dbname="test_db",
        port=5432
    ) as postgres:
        yield postgres


@pytest.fixture(scope="session")
def postgres_url(postgres_container: PostgresContainer) -> str:
    """
    Get the PostgreSQL connection URL from the container.
    """
    return postgres_container.get_connection_url().replace(
        "postgresql://", "postgresql+asyncpg://"
    )


@pytest_asyncio.fixture
async def database_engine(postgres_url: str):
    """
    Create a database engine for testing.
    Each test gets a fresh engine instance.
    """
    # This will be implemented when we have the engine module
    # engine = create_engine(postgres_url, echo=False)
    # yield engine
    # await engine.dispose()
    
    # For now, return the URL until we implement the engine
    return postgres_url


@pytest_asyncio.fixture
async def database_session(database_engine):
    """
    Create a database session for testing.
    Each test gets an isolated transaction that's rolled back.
    """
    # This will be implemented when we have the session module
    # async with create_session(database_engine) as session:
    #     # Start a transaction
    #     transaction = await session.begin()
    #     
    #     yield session
    #     
    #     # Rollback the transaction to isolate tests
    #     await transaction.rollback()
    
    # For now, return a mock until we implement sessions
    return None


@pytest_asyncio.fixture
async def clean_database(database_engine):
    """
    Ensure we have a clean database with all tables created.
    This runs before each test that needs a clean slate.
    """
    # This will be implemented when we have the models
    # async with database_engine.begin() as conn:
    #     await conn.run_sync(Base.metadata.drop_all)
    #     await conn.run_sync(Base.metadata.create_all)
    
    # For now, just return the engine
    return database_engine


# Test data factories (will be expanded when models are implemented)
@pytest.fixture
def project_factory():
    """
    Factory for creating test Project instances.
    Uses factory-boy when models are implemented.
    """
    def _create_project(**kwargs):
        # This will use factory-boy when implemented
        # return ProjectFactory(**kwargs)
        return {
            "name": kwargs.get("name", "Test Project"),
            "description": kwargs.get("description", "A test project"),
            "project_idea": kwargs.get("project_idea", "Test idea"),
            "architecture": kwargs.get("architecture", {"test": True}),
            "status": kwargs.get("status", "draft"),
            **kwargs
        }
    return _create_project


@pytest.fixture
def conversation_factory():
    """
    Factory for creating test Conversation instances.
    """
    def _create_conversation(**kwargs):
        return {
            "project_id": kwargs.get("project_id", 1),
            "phase": kwargs.get("phase", "project_idea"),
            "messages": kwargs.get("messages", []),
            **kwargs
        }
    return _create_conversation


# Performance and parallel testing configurations
@pytest.fixture(autouse=True)
def configure_test_environment():
    """
    Configure the test environment for optimal parallel execution.
    This fixture runs automatically for all tests.
    """
    # Set environment variables for testing
    os.environ["TESTING"] = "true"
    os.environ["USE_UVLOOP"] = "true"
    
    # Configure logging for tests
    import logging
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)


# Markers for test categorization
def pytest_configure(config):
    """Configure custom pytest markers."""
    config.addinivalue_line(
        "markers", "unit: mark test as a unit test"
    )
    config.addinivalue_line(
        "markers", "integration: mark test as an integration test"
    )
    config.addinivalue_line(
        "markers", "slow: mark test as slow running"
    )
    config.addinivalue_line(
        "markers", "database: mark test as requiring a database"
    )


# Test collection and parallel execution helpers
def pytest_collection_modifyitems(config, items):
    """
    Modify test collection for better parallel execution.
    """
    for item in items:
        # Add database marker to integration tests
        if "integration" in str(item.fspath):
            item.add_marker(pytest.mark.database)
        
        # Add unit marker to unit tests  
        if "unit" in str(item.fspath):
            item.add_marker(pytest.mark.unit)


# Database isolation helpers for parallel testing
@pytest.fixture
def isolated_database_name():
    """
    Generate a unique database name for test isolation.
    Used when tests need complete database isolation.
    """
    import uuid
    return f"test_db_{uuid.uuid4().hex[:8]}"


# Async utilities
@pytest_asyncio.fixture
async def async_client():
    """
    Create an async client for testing web endpoints.
    Will be useful when testing API integration.
    """
    # This will be implemented when we have web components
    # from httpx import AsyncClient
    # async with AsyncClient() as client:
    #     yield client
    return None