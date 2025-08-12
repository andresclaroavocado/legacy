# Project Context: Database Library for Web-Based Project Architect

## Project Overview

This is a modern, async database library that serves as a core component of the Web-Based Project Architect system. The library provides database abstraction, models, and utilities for managing projects, conversations, documents, and GitHub repositories.

## Development Philosophy

### Example-Driven Development (EDD)
- **Start with examples**: Every feature begins with a concrete, working example
- **Examples as documentation**: Examples in `examples/` serve as living documentation
- **User-centric design**: Design APIs from the user's perspective, not implementation details

### Test-Driven Development (TDD)
- **Tests first**: Write tests before implementation
- **Real databases**: Use actual PostgreSQL instances, not mocks
- **100% coverage**: Aim for complete test coverage
- **Parallel execution**: Tests designed to run in parallel

## Key Requirements

### Technical Requirements
- **Python 3.11+**: Use latest Python features
- **Async-first**: All database operations must be async
- **uvloop**: Use uvloop for enhanced performance
- **SQLAlchemy 2.0+**: Modern async ORM
- **PostgreSQL**: Primary database (with potential for multi-database support)

### Quality Requirements
- **100% test coverage**: No exceptions
- **No mocks in database tests**: Use real databases via testcontainers
- **Parallel testing**: Tests must run safely in parallel
- **Type hints**: Full type annotation coverage
- **Documentation**: Comprehensive docs with examples

## Project Structure

```
database-library/
├── legacy/                    # Original database models
│   └── database/
│       ├── __init__.py
│       └── models.py
├── src/
│   └── database_lib/
│       ├── __init__.py
│       ├── engine.py          # Async engine setup
│       ├── session.py         # Session management
│       ├── base.py            # Base model class
│       ├── models/            # Domain models
│       ├── repositories/      # Repository pattern
│       ├── services/          # Business logic
│       └── utils/             # Utilities
├── tests/
│   ├── unit/                  # Unit tests
│   ├── integration/           # Integration tests
│   └── fixtures/              # Test fixtures
├── examples/                  # Working examples
├── docs/                      # Documentation
├── pyproject.toml            # Project configuration
├── README.md                 # Project overview
├── ARCHITECTURE.md           # Architecture documentation
└── CLAUDE.md                 # This file
```

## Core Models (from Legacy)

### Project
- Central entity for project management
- Tracks project idea, architecture, status
- JSON field for flexible architecture storage

### Conversation
- Manages conversation phases and messages
- Links to projects
- Stores conversation history as JSON

### Document
- Project documentation management
- Supports different document types
- File path tracking

### Repository
- GitHub repository tracking
- Links repositories to projects
- Supports different repository types

## Development Workflow

### Phase 1: Foundation
1. Set up project structure and dependencies
2. Create async database engine and session management
3. Implement base model with common functionality
4. Set up testing infrastructure with testcontainers

### Phase 2: Core Models
1. Migrate legacy models to new async structure
2. Add validation and business logic
3. Implement repository pattern
4. Create comprehensive test suite

### Phase 3: Services Layer
1. Implement high-level service classes
2. Add business logic and workflows
3. Create examples for common use cases
4. Performance optimization

### Phase 4: Advanced Features
1. Migration utilities
2. Query optimization
3. Monitoring and observability
4. Documentation and examples

## Testing Strategy

### Database Testing
- Use testcontainers for real PostgreSQL instances
- Each test gets isolated database
- Automatic cleanup and teardown
- Support for parallel test execution

### Test Categories
- **Unit tests**: Individual component testing
- **Integration tests**: Cross-component functionality
- **Performance tests**: Query and connection performance
- **End-to-end tests**: Full workflow testing

## Dependencies

### Core Dependencies
```toml
[tool.poetry.dependencies]
python = "^3.11"
sqlalchemy = "^2.0"
asyncpg = "^0.29"
uvloop = "^0.19"
pydantic = "^2.5"
alembic = "^1.13"
```

### Development Dependencies
```toml
[tool.poetry.group.dev.dependencies]
pytest = "^7.4"
pytest-asyncio = "^0.23"
pytest-xdist = "^3.5"
pytest-cov = "^4.1"
testcontainers = "^4.0"
factory-boy = "^3.3"
ruff = "^0.1"
mypy = "^1.8"
```

## Commands to Remember

### Testing
```bash
# Run all tests
pytest

# Run tests in parallel
pytest -n auto

# Run with coverage
pytest --cov=database_lib --cov-report=html

# Run specific test category
pytest tests/unit/
pytest tests/integration/
```

### Code Quality
```bash
# Format code
ruff format .

# Lint code
ruff check .

# Type checking
mypy src/

# Full quality check
ruff check . && ruff format . && mypy src/ && pytest
```

### Database Operations
```bash
# Create migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## Performance Considerations

### Connection Management
- Use connection pooling for all database operations
- Configure pool sizes based on expected load
- Monitor connection health and implement recovery

### Query Optimization
- Use async session management
- Implement lazy loading strategies
- Add query result caching where appropriate
- Monitor and optimize slow queries

## Security Notes

- Never commit database credentials
- Use environment variables for configuration
- Implement parameterized queries to prevent SQL injection
- Add audit logging for sensitive operations

## Integration Points

This library integrates with:
- **Web framework**: FastAPI/Starlette for API endpoints
- **Message queues**: For async task processing
- **Caching**: Redis for query result caching
- **Monitoring**: OpenTelemetry for observability
- **GitHub API**: For repository management

## Next Steps

1. Review and approve architecture
2. Create GitHub issues for development phases
3. Set up development environment
4. Begin with foundation phase implementation

## Notes

- Legacy code is preserved in `legacy/` folder
- All new development follows modern async patterns
- Focus on developer experience and API ergonomics
- Maintain backward compatibility where possible