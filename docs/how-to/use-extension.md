# Work with measurement references

## Override the Item baseline for one Asset

Use a Point and a radius to describe a circular area around a station.
Here the east component uses a velocity of −1.2 mm/year within 50 metres
of the station. The Item keeps its footprint default.

```python
from datetime import UTC, datetime

import pystac
from pystac.extensions.mref import Geometry, MeasurementReferenceExtension, Reference

item = pystac.Item(
    "velocity",
    {
        "type": "Polygon",
        "coordinates": [[[12, 41], [13, 41], [13, 42], [12, 42], [12, 41]]],
    },
    [12, 41, 13, 42],
    datetime.now(UTC),
    {},
)
item.add_asset("east", pystac.Asset("east.tif"))
ext = MeasurementReferenceExtension.ext(item, add_if_missing=True)
ext.references = [Reference.create(type="baseline", scope="footprint")]

east = MeasurementReferenceExtension.ext(item.assets["east"])
east.references = [
    Reference.create(
        type="baseline",
        geometry=Geometry.create(type="Point", coordinates=[12.49, 41.89]),
        radius=50,
        quantity="velocity",
        value=-1.2,
        unit="mm/year",
    )
]
east.validate()
document = item.to_dict()
```

## Restore inheritance

An Asset inherits the Item's references until it supplies its own complete
array. Assign `east.references = None` to restore inheritance. Editing a nested
inherited reference directly changes the Item. Assign a new array first to
keep the change local.

```python
east.references = None
assert east.references == ext.references
east.validate()
```

## Diagnose validation errors

Use exactly one of a geometry or `scope="footprint"`. Radius is in metres and
requires a Point. A scalar value requires both quantity and unit. Setters allow
partial edits. Call `ext.validate()` to check the whole Item against the bundled
extension schema offline. Invalid metadata raises `jsonschema.ValidationError`.
PySTAC's separate `item.validate()` may try to fetch the proposed schema URI.


If validation fails, inspect the error path. This example deliberately
sets an empty override, then removes it.

```python
from jsonschema import ValidationError

east.references = []
try:
    east.validate()
except ValidationError as error:
    print(error.json_path, error.message)
finally:
    east.clear("references")
ext.validate()
```

See the [field rules](../reference/fields.md) for valid combinations.
