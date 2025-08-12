# Examples - Example-Driven Development

This directory contains working examples that demonstrate how to use the database library. Following Example-Driven Development (EDD), these examples are created first to define the API and usage patterns, then tests are written, and finally the implementation follows.

## Structure

```
examples/
├── 01_basic_usage/          # Basic database operations
├── 02_models/               # Working with models
├── 03_repositories/         # Repository pattern usage
├── 04_services/             # Service layer examples
├── 05_async_operations/     # Advanced async patterns
├── 06_transactions/         # Transaction handling
├── 07_performance/          # Performance optimization
└── 08_testing/              # Testing patterns
```

## Example-Driven Development Workflow

1. **Write the Example**: Start with how you want to use the API
2. **Define the Interface**: Extract the interface from the example
3. **Write Tests**: Create tests based on the example behavior
4. **Implement**: Build the actual implementation to make tests pass

## Running Examples

Each example directory contains:
- `example.py` - The main example code
- `README.md` - Explanation and context
- `requirements.txt` - Specific dependencies (if any)

```bash
# Run a specific example
cd examples/01_basic_usage
python example.py

# Run with different database
DATABASE_URL=postgresql+asyncpg://user:pass@localhost/db python example.py
```

## Example Categories

### 1. Basic Usage
Simple operations like connecting, creating tables, and basic CRUD operations.

### 2. Models
Working with the core models: Project, Conversation, Document, Repository.

### 3. Repositories
Using the repository pattern for data access.

### 4. Services
High-level business logic operations.

### 5. Async Operations
Advanced async patterns, connection pooling, and concurrent operations.

### 6. Transactions
Transaction handling, rollbacks, and consistency patterns.

### 7. Performance
Optimization techniques, batching, and performance monitoring.

### 8. Testing
Testing patterns using real databases and parallel execution.

## Contributing Examples

When adding new features:

1. **Start with an example** in the appropriate directory
2. Make it **executable and self-contained**
3. Include **error handling** and **cleanup**
4. Add **comprehensive comments** explaining the patterns
5. Include a **README.md** with context and usage

## Environment Setup

Examples use environment variables for configuration:

```bash
# Database connection
export DATABASE_URL="postgresql+asyncpg://user:pass@localhost/dbname"

# Testing database  
export TEST_DATABASE_URL="postgresql+asyncpg://user:pass@localhost/testdb"

# Performance settings
export USE_UVLOOP=true
export DATABASE_POOL_SIZE=10
```