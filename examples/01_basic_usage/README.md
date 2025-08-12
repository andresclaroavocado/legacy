# Basic Usage Example

This example demonstrates the basic API we want to achieve for the database library. It's written **before** the implementation exists, following Example-Driven Development (EDD) principles.

## What This Example Shows

### 1. Simple Engine Creation
```python
engine = create_engine(database_url, echo=True)
```

### 2. Clean Session Management
```python
async with create_session(engine) as session:
    # Database operations here
    pass
```

### 3. Intuitive Model Usage
```python
project = Project(
    name="My Project",
    description="A great project",
    project_idea="Build something amazing",
    architecture={"framework": "FastAPI"},
    status="draft"
)
```

### 4. Standard CRUD Operations
```python
# Create
session.add(project)
await session.commit()

# Read
result = await session.execute(select(Project).where(Project.status == "draft"))
projects = result.scalars().all()
```

## Development Workflow

1. **Example First**: This file defines how we WANT to use the library
2. **Tests Next**: Write tests that verify this behavior works
3. **Implementation Last**: Build the actual code to make tests pass

## Running This Example

Currently, this example doesn't work because the implementation doesn't exist yet. It serves as a specification for what we want to build.

```bash
# This will show the intended API (but won't actually work yet)
python example.py
```

Once implemented, it should:
- Connect to a PostgreSQL database
- Create and query Project records
- Handle errors gracefully
- Use async/await throughout
- Clean up resources properly

## Environment Variables

```bash
export DATABASE_URL="postgresql+asyncpg://user:pass@localhost/dbname"
```

## Next Steps

1. Create tests based on this example in `tests/integration/test_basic_usage.py`
2. Implement `database_lib.engine.create_engine()`
3. Implement `database_lib.session.create_session()`
4. Implement `database_lib.models.Project`
5. Make this example actually work!

## Design Goals

This example drives these implementation requirements:

- **Async-first**: All operations use async/await
- **Resource management**: Proper cleanup with context managers
- **Type safety**: Full type hints throughout
- **Error handling**: Clear error types and messages
- **Performance**: Connection pooling and optimization
- **Simplicity**: Easy-to-use API for common operations