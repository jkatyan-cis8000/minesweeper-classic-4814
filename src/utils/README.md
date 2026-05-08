# Utils Layer

Pure helper functions with no domain logic and no internal imports.

These are utility functions that could be extracted to a separate package.

## Rules

- May import from `utils` only (no `src/` imports)
- No business logic or domain-specific code
- Should be stateless
