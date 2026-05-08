# Config Layer

Contains constants, settings, and environment configuration.

Configuration is loaded once at startup and provides immutable or slowly-changing values.

## Rules

- May import from `types` and `config`
- Should not contain runtime configuration (use env vars for that)
- Constants should be defined here (e.g., difficulty levels, board sizes)
