# Runtime Layer

Application lifecycle, orchestration, and wiring.

This layer starts the application, connects all the pieces, and manages
the application's execution flow.

## Rules

- May import from `types`, `config`, `repo`, `service`, `providers`, and `runtime`
- Should not contain business logic
- Handles startup, shutdown, and error handling
