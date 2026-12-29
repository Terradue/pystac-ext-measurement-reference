"""Check the proposal against real PySTAC objects."""

import json
from datetime import UTC, datetime
from pathlib import Path

import pytest
from jsonschema import ValidationError

import pystac
from pystac.extensions.mref import (
    Geometry,
    Reference,
)
from pystac.extensions.mref import MeasurementReferenceExtension as MRef


@pytest.fixture
def item() -> pystac.Item:
    """Create an Item with a data asset."""
    obj = pystac.Item("test", None, None, datetime.now(UTC), {})
    obj.add_asset("data", pystac.Asset("data.tif"))
    return obj


@pytest.mark.parametrize(
    "path",
    sorted(Path(__file__).with_name("examples").glob("*.json")),
    ids=lambda p: p.stem,
)
def test_examples(path: Path) -> None:
    """Round-trip every declared array through the typed API."""
    item = pystac.Item.from_dict(json.loads(path.read_text()))
    MRef.ext(item).validate()
    for obj in [item, *item.assets.values()]:
        ext = MRef.ext(obj)
        if "mref:references" in ext.properties:
            original = ext.properties["mref:references"]
            ext.references = ext.references
            assert ext.properties["mref:references"] == original
    MRef.ext(pystac.Item.from_dict(item.to_dict())).validate()


def test_override(item: pystac.Item) -> None:
    """An asset replaces the full default until cleared."""
    default = MRef.ext(item, add_if_missing=True)
    default.apply(references=[Reference.create(type="baseline", scope="footprint")])
    asset = MRef.ext(item.assets["data"])
    assert asset.references == default.references
    point = Geometry.create(type="Point", coordinates=[12, 45])
    asset.references = [
        Reference.create(
            type="custom",
            geometry=point,
            radius=2,
            quantity="velocity",
            value=-1,
            unit="mm/year",
        )
    ]
    asset.validate()
    assert asset.references and len(asset.references) == 1
    assert asset.references[0].geometry == point
    assert default.references and default.references[0].scope == "footprint"
    asset.references = None
    assert asset.references == default.references


@pytest.mark.parametrize(
    "fields",
    [
        {},
        {"scope": "footprint", "value": 0},
        {"scope": "footprint", "radius": 2},
        {"scope": "footprint", "geometry": {"type": "Point", "coordinates": [0, 0]}},
        {"geometry": {"type": "Point", "coordinates": [0, 91]}},
    ],
)
def test_invalid_override(item: pystac.Item, fields: dict[str, object]) -> None:
    """A valid default cannot hide an invalid asset."""
    ext = MRef.ext(item, add_if_missing=True)
    ext.references = [Reference.create(type="baseline", scope="footprint")]
    item.assets["data"].extra_fields["mref:references"] = [
        {"type": "validation", **fields}
    ]
    with pytest.raises(ValidationError):
        ext.validate()


def test_collection_asset() -> None:
    """Reject collection assets before registration."""
    owner = pystac.Collection(
        "test",
        "test",
        pystac.Extent(
            pystac.SpatialExtent([[-1, -1, 1, 1]]),
            pystac.TemporalExtent([[None, None]]),
        ),
    )
    asset = pystac.Asset("test.tif")
    owner.add_asset("test", asset)
    with pytest.raises(pystac.ExtensionTypeError):
        MRef.ext(asset, add_if_missing=True)
    assert not MRef.has_extension(owner)
