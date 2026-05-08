# Types Layer

Contains pure type definitions with no logic or behavior.

Types defined here are the source of truth for data shapes throughout the application.
All other layers import from `types` and trust the validity of type instances.

## Rules

- No imports from other `src/` layers
- No business logic, only type definitions
- Use Python's `typing` module for type hints
