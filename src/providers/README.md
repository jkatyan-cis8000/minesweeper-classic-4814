# Providers Layer

Cross-cutting concerns that are shared across layers.

Examples: authentication, telemetry, external connectors, feature flags.

## Rules

- May import from `types`, `config`, `utils`, and `providers`
- Should be stateless or manage their own state
- Provide reusable services that don't belong to a specific layer
