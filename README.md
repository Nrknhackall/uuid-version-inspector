# UUID Version Inspector

Inspect UUID strings and report canonical form, variant, version, and version-specific fields where available. UUIDv1/v6 node values can contain stable machine identifiers; avoid sharing that output if the value is sensitive. No UUIDs are generated or transmitted.

```powershell
python uuid_version_inspector.py 550e8400-e29b-41d4-a716-446655440000
```

Requires Python 3.10+ and uses the standard library. Run tests with `python -m unittest discover -s tests -v`.
