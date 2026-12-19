import json
from pathlib import Path

from jsonschema import validate

SCHEMA_DIR = Path(__file__).resolve().parent.parent / "schemas"


def assert_schema(instance, schema_name: str) -> None:
    """Fails the test if the response body doesn't match the JSON schema."""
    with open(SCHEMA_DIR / schema_name, encoding="utf-8") as f:
        validate(instance=instance, schema=json.load(f))
