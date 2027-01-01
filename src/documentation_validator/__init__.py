"""Local, read-only documentation validation tooling for HL-STD-005."""

__version__ = "0.1.0"

from .engine import ValidationResult, load_baseline, validate_repository

__all__ = ["ValidationResult", "load_baseline", "validate_repository"]
