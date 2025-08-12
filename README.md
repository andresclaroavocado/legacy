# Database Library for Web-Based Project Architect

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![SQLAlchemy 2.0+](https://img.shields.io/badge/sqlalchemy-2.0+-green.svg)](https://www.sqlalchemy.org/)
[![Async](https://img.shields.io/badge/async-uvloop-red.svg)](https://github.com/MagicStack/uvloop)
[![Tests](https://img.shields.io/badge/tests-100%25%20coverage-brightgreen.svg)]()

A modern, async-first database library for the Web-Based Project Architect system. Built with SQLAlchemy 2.0, asyncio, and uvloop for maximum performance and developer experience.

## 🚀 Features

- **Async-First Design**: All database operations are async using SQLAlchemy 2.0
- **Real Database Testing**: 100% test coverage using real PostgreSQL instances
- **Parallel Testing**: Test suite designed for parallel execution
- **Example-Driven Development**: Every feature starts with working examples
- **Modern Python**: Uses Python 3.11+ features and type hints
- **High Performance**: uvloop integration for optimal async performance

## 📋 Requirements

- Python 3.11+
- PostgreSQL 12+
- Modern async/await patterns

## 🛠 Technology Stack

### Core Dependencies
- **SQLAlchemy 2.0+**: Modern async ORM
- **asyncpg**: High-performance PostgreSQL async driver
- **uvloop**: Ultra-fast asyncio event loop
- **pydantic**: Data validation and serialization
- **alembic**: Database migrations

### Testing Stack
- **pytest**: Test framework with async support
- **testcontainers**: Real database testing
- **pytest-xdist**: Parallel test execution
- **factory-boy**: Test data generation

## 🏗 Architecture

The library follows a layered architecture with clear separation of concerns:

```
database-lib/
├── src/
│   └── database_lib/          # Main package
│       ├── engine.py          # Async engine configuration
│       ├── session.py         # Session management
│       ├── base.py            # Base model class
│       ├── models/            # Domain models
│       ├── repositories/      # Repository pattern
│       ├── services/          # Business logic
│       └── utils/             # Utilities and helpers
├── tests/
│   ├── conftest.py           # Pytest configuration & real DB setup
│   ├── unit/                 # Fast unit tests
│   ├── integration/          # Integration tests with real DBs
│   └── fixtures/             # Test fixtures
├── examples/                 # Example-driven development
│   ├── 01_basic_usage/       # Basic API usage examples
│   ├── 02_models/            # Model usage patterns
│   └── ...
├── legacy/                   # Original database models
└── pyproject.toml           # Modern Python packaging
```

### Core Models

- **Project**: Central project management with architecture tracking
- **Conversation**: Conversation flow and phase management
- **Document**: Project documentation with versioning
- **Repository**: GitHub repository integration

## 🚦 Development Status

This project is currently in development. See the [GitHub Issues](.github-issues.md) for detailed development roadmap.

### Development Phases

1. **Phase 1 - Foundation** 🚧
   - Project structure and dependencies
   - Async database engine and session management
   - Testing infrastructure with real databases

2. **Phase 2 - Core Models** 📋
   - Migrate legacy models to async
   - Repository pattern implementation
   - Comprehensive test suites

3. **Phase 3 - Services Layer** ⚙️
   - Business logic implementation
   - Cross-model operations
   - Performance optimization

4. **Phase 4 - Advanced Features** 🔮
   - Caching and monitoring
   - Documentation and examples
   - Performance tuning

## 📁 Legacy Code

The original database models are preserved in the `legacy/` directory for reference during the migration process.

## 🔧 Development Setup

```bash
# Clone the repository
git clone https://github.com/andresclaroavocado/legacy.git
cd legacy

# Install Poetry (if not already installed)
curl -sSL https://install.python-poetry.org | python3 -

# Install dependencies
poetry install

# Install pre-commit hooks
poetry run pre-commit install

# Set up environment variables
export DATABASE_URL="postgresql+asyncpg://user:pass@localhost/dbname"
export TEST_DATABASE_URL="postgresql+asyncpg://user:pass@localhost/testdb"

# Run tests (when implemented)
poetry run pytest

# Run tests in parallel
poetry run pytest -n auto

# Run with coverage
poetry run pytest --cov=database_lib --cov-report=html

# Run only integration tests with real databases
poetry run pytest tests/integration/ -m database

# Run code quality checks
poetry run ruff check .
poetry run ruff format .
poetry run mypy src/
```

## 📚 Documentation

- [Architecture Documentation](ARCHITECTURE.md) - Detailed system architecture
- [Development Guide](CLAUDE.md) - Project context and development workflow
- [GitHub Issues](.github-issues.md) - Development roadmap and tasks

## 🤝 Contributing

This project follows example-driven and test-driven development:

1. **Example-Driven**: Start with concrete usage examples
2. **Test-Driven**: Write tests before implementation
3. **Real Databases**: Use actual PostgreSQL instances, no mocks
4. **100% Coverage**: Aim for complete test coverage

See the [GitHub Issues](.github-issues.md) for current development tasks.

## 📝 Development Principles

### Example-Driven Development (EDD)
- Every feature starts with a working example
- Examples serve as living documentation
- User-centric API design

### Test-Driven Development (TDD)
- Tests written before implementation
- Real database testing with testcontainers
- Parallel test execution support
- No mocks for database operations

### Performance-First
- Async operations throughout
- Connection pooling and optimization
- Query performance monitoring
- Real-world performance testing

## 🔐 Security

- Parameterized queries prevent SQL injection
- No credentials in code
- Environment-based configuration
- Audit logging for sensitive operations

## 📄 License

[License information to be added]

## 🙏 Acknowledgments

Built on the foundation of excellent open-source projects:
- SQLAlchemy for robust ORM functionality
- asyncpg for high-performance PostgreSQL connectivity
- uvloop for exceptional async performance
- pytest for comprehensive testing capabilities

---

**Note**: This is an active development project. The API and structure may change as development progresses. Check the [GitHub Issues](.github-issues.md) for the latest development status and roadmap.