# First steps

Suppose a velocity product uses its entire footprint to define zero motion.
Start with a small rectangular Item and a single data Asset. Run the blocks
in order in the same Python session.

```python
from datetime import UTC, datetime

import pystac
from pystac.extensions.mref import MeasurementReferenceExtension, Reference

ring = [[12, 41], [13, 41], [13, 42], [12, 42], [12, 41]]
item = pystac.Item(
    id="velocity",
    geometry={"type": "Polygon", "coordinates": [ring]},
    bbox=[12, 41, 13, 42],
    datetime=datetime(2026, 1, 1, tzinfo=UTC),
    properties={},
)
item.add_asset("east", pystac.Asset("east.tif"))
```

Register the extension and record the baseline. An explicit zero preserves
the distinction between an assigned value and an unspecified one.

```python
ext = MeasurementReferenceExtension.ext(item, add_if_missing=True)
ext.references = [
    Reference.create(
        type="baseline",
        scope="footprint",
        quantity="velocity",
        value=0,
        unit="mm/year",
    )
]
ext.validate()
document = item.to_dict()
print(document["properties"]["mref:references"])
```

The array contains one reference. Its scope points to the Item geometry,
so the coordinates are stored only once. Read it back through the Asset.

```python
restored = pystac.Item.from_dict(document)
east = MeasurementReferenceExtension.ext(restored.assets["east"])
assert east.references and east.references[0].value == 0
assert "mref:references" not in document["assets"]["east"]
```

The Asset inherited the baseline without duplicating it in JSON. Next,
[assign a different baseline to one Asset](../how-to/use-extension.md).
