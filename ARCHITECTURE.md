# Database Library Architecture

## Overview

This library provides an async, modern database abstraction layer for the Web-Based Project Architect system. Built on SQLAlchemy 2.0+ with asyncio support and uvloop for maximum performance.

## Core Principles

- **Async-First**: All database operations are async using SQLAlchemy's async engine
- **Example-Driven Development**: All features start with working examples
- **Test-Driven Development**: 100% test coverage with real database testing
- **Performance**: Uses uvloop and connection pooling for optimal performance
- **Parallel Testing**: Test suite designed for parallel execution

## Project Structure

```
database-lib/
├── src/
│   └── database_lib/          # Main package
│       ├── __init__.py
│       ├── engine.py          # Async engine setup
│       ├── session.py         # Session management  
│       ├── base.py            # Base model class
│       ├── models/            # Domain models
│       │   ├── __init__.py
│       │   ├── project.py
│       │   ├── conversation.py
│       │   ├── document.py
│       │   └── repository.py
│       ├── repositories/      # Repository pattern
│       │   ├── __init__.py
│       │   ├── base.py
│       │   └── ...
│       ├── services/          # Business logic
│       │   ├── __init__.py
│       │   └── ...
│       └── utils/             # Utilities
│           ├── __init__.py
│           ├── testing.py
│           └── migrations.py
├── tests/
│   ├── conftest.py           # Pytest configuration
│   ├── unit/                 # Unit tests
│   ├── integration/          # Integration tests
│   └── fixtures/             # Test fixtures
├── examples/                 # Working examples (EDD)
│   ├── 01_basic_usage/
│   ├── 02_models/
│   └── ...
├── docs/                     # Documentation
├── legacy/                   # Original database models
│   └── database/
├── pyproject.toml           # Project configuration
├── .pre-commit-config.yaml  # Code quality hooks
└── .github/workflows/       # CI/CD
```

## Architecture Components

### 1. Core Database Layer (`src/database_lib/`)

#### `engine.py`
- Async SQLAlchemy engine configuration
- Connection pooling setup
- Database URL handling
- Migration support integration

#### `session.py`
- Async session management
- Context managers for database operations
- Transaction handling
- Session lifecycle management

#### `base.py`
- Base model class with common functionality
- Timestamp mixins
- JSON field serialization
- Query utilities

### 2. Models Layer (`models/`)

#### Core Models
- `Project`: Central project management
- `Conversation`: Conversation tracking and phases
- `Document`: Project documentation management
- `Repository`: GitHub repository tracking

#### Model Features
- Async relationship loading
- Validation hooks
- Audit trails
- Soft deletes where appropriate

### 3. Repository Pattern (`repositories/`)

#### Base Repository (`repositories/base.py`)
- Generic CRUD operations
- Async query building
- Pagination support
- Filtering and sorting

#### Specialized Repositories
- `ProjectRepository`: Project-specific queries and operations
- `ConversationRepository`: Conversation management
- `DocumentRepository`: Document operations
- `RepositoryRepository`: GitHub repo management

### 4. Services Layer (`services/`)

#### `ProjectService`
- High-level project operations
- Business logic implementation
- Cross-model operations

#### `ConversationService`
- Conversation flow management
- Phase transitions
- Message handling

### 5. Database Utilities (`utils/`)

#### `migrations.py`
- Alembic integration
- Schema versioning
- Migration utilities

#### `testing.py`
- Test database setup
- Fixture management
- Database cleanup utilities

## Technology Stack

### Core Dependencies
- **SQLAlchemy 2.0+**: Modern async ORM
- **asyncpg**: PostgreSQL async driver
- **uvloop**: High-performance event loop
- **pydantic**: Data validation and serialization
- **alembic**: Database migrations

### Testing Stack
- **pytest**: Test framework
- **pytest-asyncio**: Async test support
- **pytest-xdist**: Parallel test execution
- **testcontainers**: Real database testing
- **factory-boy**: Test data generation

## Database Design

### Schema Overview
```sql
-- Projects table
CREATE TABLE projects (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    project_idea TEXT NOT NULL,
    architecture JSONB,
    status VARCHAR(50) DEFAULT 'draft',
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP
);

-- Conversations table
CREATE TABLE conversations (
    id SERIAL PRIMARY KEY,
    project_id INTEGER REFERENCES projects(id),
    phase VARCHAR(100) DEFAULT 'project_idea',
    messages JSONB DEFAULT '[]',
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP
);

-- Documents table
CREATE TABLE documents (
    id SERIAL PRIMARY KEY,
    project_id INTEGER REFERENCES projects(id),
    name VARCHAR(255) NOT NULL,
    content TEXT,
    doc_type VARCHAR(100),
    file_path VARCHAR(500),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP
);

-- Repositories table
CREATE TABLE repositories (
    id SERIAL PRIMARY KEY,
    project_id INTEGER REFERENCES projects(id),
    name VARCHAR(255) NOT NULL,
    description TEXT,
    repo_type VARCHAR(100),
    github_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP
);
```

## Development Workflow

### 1. Example-Driven Development
- Start with concrete usage examples
- Create examples in `examples/` directory
- Examples serve as living documentation

### 2. Test-Driven Development
- Write tests before implementation
- Use real PostgreSQL databases (via testcontainers)
- Aim for 100% test coverage
- No mocks - test real database interactions

### 3. Parallel Testing Strategy
- Each test uses isolated database
- Tests can run in parallel using pytest-xdist
- Database cleanup handled automatically
- Fixtures designed for parallel execution

## Performance Considerations

### Connection Pooling
- Async connection pools for all database operations
- Configurable pool sizes based on environment
- Connection health checks and recovery

### Query Optimization
- Lazy loading with explicit relationship control
- Query result caching where appropriate
- Bulk operations for large datasets
- Index optimization

### Monitoring
- Query performance logging
- Connection pool metrics
- Slow query identification

## Configuration

### Environment Variables
```bash
# Database Configuration
DATABASE_URL=postgresql+asyncpg://user:pass@localhost/dbname
DATABASE_POOL_SIZE=10
DATABASE_MAX_OVERFLOW=20

# Testing Configuration
TEST_DATABASE_URL=postgresql+asyncpg://user:pass@localhost/testdb
PYTEST_WORKERS=auto

# Performance
USE_UVLOOP=true
```

## Migration Strategy

### Alembic Integration
- Automatic migration generation
- Environment-specific migrations
- Data migration support
- Rollback capabilities

## Security Considerations

- SQL injection prevention through parameterized queries
- Connection string encryption
- Audit logging for sensitive operations
- Access control integration points

## Future Enhancements

1. **Read Replicas**: Support for read/write splitting
2. **Caching Layer**: Redis integration for query caching
3. **Observability**: OpenTelemetry integration
4. **Sharding**: Horizontal scaling support
5. **Event Sourcing**: Event-driven architecture components