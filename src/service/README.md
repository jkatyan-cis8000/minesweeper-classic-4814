# Service Layer

Business logic and domain rules.

Services coordinate between types, config, repo, and providers to implement
the core functionality of the application.

## Rules

- May import from `types`, `config`, `repo`, `providers`, and `service`
- Contains the core domain logic
- Should be testable without UI or runtime dependencies
