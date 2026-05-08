# UI Layer

User-facing surfaces: CLI, web, GUI.

The UI layer handles all user interaction and displays.

## Rules

- May import from `types`, `config`, `service`, `runtime`, `providers`, and `ui`
- Should not contain business logic
- Parse user input into types at the boundary
