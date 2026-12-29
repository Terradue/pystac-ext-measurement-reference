"""Generate typed accessors while retaining the complete proposal for validation."""

import json
from pathlib import Path

from pystac_ext_generator import generate

directory = Path(__file__).resolve().parents[1] / "src/pystac/extensions"
original = (directory / "mref-schema.json").read_text(encoding="utf-8")
schema = json.loads(original)
# The oneOf branches constrain presence on a single record. The generator
# otherwise interprets them as distinct records and emits list[Any].
del schema["definitions"]["reference"]["oneOf"]
# Coordinates are required but only described inside conditional branches.
schema["definitions"]["geometry"]["properties"]["coordinates"] = {
    "type": "array",
    "items": {},
}
source, warnings = generate(schema, include_validation=True)
if warnings:
    raise RuntimeError(warnings)
# Use the untouched Draft-07 schema instead of the generator's expanded copy.
start = source.index("SCHEMA: dict")
end = source.index("FIELD_TARGETS =", start)
source = (
    source[:start]
    + 'SCHEMA: dict[str, Any] = json.loads(Path(__file__).with_name("mref-schema.json").read_text(encoding="utf-8"))\n'
    + source[end:]
)
source = source.replace(
    "from dataclasses import dataclass",
    "from dataclasses import dataclass\nfrom pathlib import Path",
)
# The generic asset target also accepts Collection assets, outside mref scope.
source = source.replace(
    "    for object_type, target in target_types:",
    """    if isinstance(obj, pystac.Asset) and isinstance(obj.owner, pystac.Collection):
        raise pystac.ExtensionTypeError("Measurement references require an Item asset")
    for object_type, target in target_types:""",
)
(directory / "mref.py").write_text(source, encoding="utf-8")
