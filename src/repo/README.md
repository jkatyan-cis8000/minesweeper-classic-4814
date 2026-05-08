# Repo Layer

Data access layer - interacts with database, files, or external state.

This layer translates between domain types and storage formats.

## Rules

- May import from `types`, `config`, and `repo`
- Should not contain business logic
- Provide CRUD operations for domain entities
