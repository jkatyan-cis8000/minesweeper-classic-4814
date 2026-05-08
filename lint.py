#!/usr/bin/env python3
"""
Linter for enforcing source architecture rules.

Rules enforced:
1. Every file under src/ belongs in exactly one layer directory.
2. Imports may only target layers in the file's "may import from" set.
3. No file exceeds 300 lines.

Layer dependency rules (forward chain: types → config → repo → service → runtime → ui):
- types: may import from types
- config: may import from types, config
- repo: may import from types, config, repo
- service: may import from types, config, repo, providers, service
- runtime: may import from types, config, repo, service, providers, runtime
- ui: may import from types, config, service, runtime, providers, ui
- providers: may import from types, config, utils, providers
- utils: may import from utils only
"""

import ast
import os
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

# Define layer hierarchy and allowed imports
LAYER_ORDER = ["types", "config", "repo", "service", "runtime", "ui", "providers", "utils"]

ALLOWED_IMPORTS: Dict[str, Set[str]] = {
    "types": {"types"},
    "config": {"types", "config"},
    "repo": {"types", "config", "repo"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
    "providers": {"types", "config", "utils", "providers"},
    "utils": {"utils"},
}

MAX_LINES = 300

SRC_DIR = Path(__file__).parent / "src"


def get_layer(filepath: Path) -> str:
    """Get the layer name for a file path."""
    rel_path = filepath.relative_to(SRC_DIR)
    parts = rel_path.parts
    if parts:
        return parts[0]
    return ""


def get_imports(filepath: Path) -> List[str]:
    """Extract import statements from a Python file."""
    imports = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module.split(".")[0])
    except SyntaxError:
        pass
    
    return imports


def get_all_src_files() -> List[Path]:
    """Get all Python files under src/."""
    files = []
    for root, _, filenames in os.walk(SRC_DIR):
        for filename in filenames:
            if filename.endswith(".py"):
                files.append(Path(root) / filename)
    return files


def check_layer_assignment(filepath: Path) -> List[str]:
    """Check if file is in a valid layer directory."""
    errors = []
    rel_path = filepath.relative_to(SRC_DIR)
    parts = rel_path.parts
    
    if len(parts) < 1:
        errors.append(f"{filepath}: File not in any layer directory")
        return errors
    
    layer = parts[0]
    if layer not in LAYER_ORDER:
        errors.append(f"{filepath}: Invalid layer directory '{layer}'")
    
    return errors


def check_imports(filepath: Path) -> List[str]:
    """Check if imports respect layer dependency rules."""
    errors = []
    layer = get_layer(filepath)
    
    if not layer or layer not in ALLOWED_IMPORTS:
        return errors
    
    allowed = ALLOWED_IMPORTS[layer]
    imports = get_imports(filepath)
    
    for imp in imports:
        # Check if import is from src/ (internal import)
        # Import could be like "types", "types.mine", "service.game", etc.
        # We need to check the first part against allowed layers
        
        # Try to find which layer this import refers to
        found_layer = None
        for layer_name in LAYER_ORDER:
            if imp == layer_name or imp.startswith(layer_name + "."):
                found_layer = layer_name
                break
        
        if found_layer and found_layer not in allowed:
            errors.append(
                f"{filepath}: Import '{imp}' from disallowed layer '{found_layer}'. "
                f"Layer '{layer}' may only import from: {', '.join(sorted(allowed))}"
            )
    
    return errors


def check_line_count(filepath: Path) -> List[str]:
    """Check if file exceeds maximum line count."""
    errors = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        if len(lines) > MAX_LINES:
            errors.append(
                f"{filepath}: Exceeds {MAX_LINES} lines ({len(lines)} lines). "
                f"Split into smaller modules within the same layer."
            )
    except Exception:
        pass
    
    return errors


def lint() -> Tuple[bool, List[str]]:
    """Run all lints and return (success, list of errors)."""
    errors: List[str] = []
    
    if not SRC_DIR.exists():
        return False, ["src/ directory not found"]
    
    files = get_all_src_files()
    
    for filepath in files:
        errors.extend(check_layer_assignment(filepath))
        errors.extend(check_imports(filepath))
        errors.extend(check_line_count(filepath))
    
    return len(errors) == 0, errors


def main():
    """Main entry point."""
    success, errors = lint()
    
    if success:
        print("All checks passed!")
        sys.exit(0)
    else:
        print("Lint errors found:\n")
        for error in errors:
            print(f"  - {error}")
        print(f"\n{len(errors)} error(s) found.")
        sys.exit(1)


if __name__ == "__main__":
    main()
