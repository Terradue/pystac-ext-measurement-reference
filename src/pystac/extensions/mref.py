"""Generated PySTAC extension. Edit the source schema and regenerate to update."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import (
    TYPE_CHECKING,
    Any,
    ClassVar,
    Generic,
    Literal,
    TypeVar,
    cast,
)

from typing_extensions import TypedDict, Unpack

if TYPE_CHECKING:
    from collections.abc import Mapping

from pystac.extensions.base import (
    ExtensionManagementMixin,
    PropertiesExtension,
)

import pystac

SCHEMA_URI = (
    "https://stac-extensions.github.io/measurement-reference/v0.1.0/schema.json"
)
SCHEMA: dict[str, Any] = json.loads(
    Path(__file__).with_name("mref-schema.json").read_text(encoding="utf-8")
)
FIELD_TARGETS = {"mref:references": ["asset", "item"]}
FIELD_NAMES = {"references": "mref:references"}
TARGETS = ["asset", "item"]
T = TypeVar("T", bound="pystac.Item | pystac.Asset")


def _target_for(obj: object) -> str:
    """Identify supported STAC targets, checking Collection before its Catalog base."""
    target_types = (
        (pystac.Collection, "collection"),
        (pystac.Catalog, "catalog"),
        (pystac.Item, "item"),
        (pystac.Asset, "asset"),
        (pystac.ItemAssetDefinition, "item_asset"),
        (pystac.Link, "link"),
    )
    if isinstance(obj, pystac.Asset) and isinstance(obj.owner, pystac.Collection):
        raise pystac.ExtensionTypeError("Measurement references require an Item asset")
    for object_type, target in target_types:
        if isinstance(obj, object_type):
            if target not in TARGETS:
                break
            return target
    raise pystac.ExtensionTypeError(
        f"Unsupported extension target: {type(obj).__name__}"
    )


def _validation_document(obj: object) -> dict[str, Any]:
    """Serialize a real STAC owner rather than an arbitrary asset container."""
    if not isinstance(obj, pystac.STACObject):
        raise pystac.STACError("Full schema validation requires an owner")
    return obj.to_dict()


class _Unset:
    """Distinguish omitted arguments from explicit JSON null."""


_UNSET = _Unset()


def _encode(value: Any) -> Any:
    """Convert generated objects at any depth into plain JSON containers."""
    if isinstance(value, _Object):
        value = value.properties
    if isinstance(value, dict):
        return {key: _encode(child) for key, child in value.items()}
    if isinstance(value, (list, tuple)):
        return [_encode(child) for child in value]
    return value


def _decode(value: Any, codec: Any) -> Any:
    """Wrap schema-declared objects while retaining live backing dictionaries."""
    if value is None or codec is None:
        return value
    kind, detail = codec
    if kind == "object":
        return _MODELS[detail].from_dict(value)
    if kind == "list":
        return _decode_list(value, detail)
    raise ValueError(f"Unknown conversion: {kind}")


def _decode_list(value: Any, codec: Any) -> list[Any]:
    """Decode the elements of a schema-declared array."""
    if not isinstance(value, list):
        raise TypeError("Expected a JSON array")
    return [_decode(child, codec) for child in value]


_O = TypeVar("_O", bound="_Object")


@dataclass
class _Object:
    """Live wrapper around JSON, following PySTAC value-object conventions."""

    _members: ClassVar[dict[str, str]] = {}
    properties: dict[str, Any]

    def __post_init__(self) -> None:
        """Require a JSON object as the live backing value."""
        if not isinstance(self.properties, dict):
            raise TypeError(f"{type(self).__name__} requires a dictionary")

    @classmethod
    def from_dict(
        cls: type[_O], properties: dict[str, Any], *, copy: bool = False
    ) -> _O:
        """Wrap by reference, or request an independent copy."""
        from copy import deepcopy

        return cls(deepcopy(properties) if copy else properties)

    def to_dict(self) -> dict[str, Any]:
        """Return the live backing JSON dictionary, as PySTAC Render does."""
        return self.properties

    def _apply(self, values: Mapping[str, object]) -> None:
        """Check update names before changing the backing dictionary."""
        unknown = values.keys() - self._members.keys()
        if unknown:
            raise TypeError(f"Unknown fields: {sorted(unknown)}")
        for name, value in values.items():
            if not isinstance(value, _Unset):
                setattr(self, name, value)

    def clear(self, name: str) -> None:
        """Remove a member using its Python attribute name."""
        self.properties.pop(self._members[name], None)

    def set_null(self, name: str) -> None:
        """Store explicit JSON null using a Python member name."""
        self.properties[self._members[name]] = None

    def __repr__(self) -> str:
        return f"<{type(self).__name__} {self.properties!r}>"


class _ReferenceCreate(TypedDict, total=False):
    """Schema-derived keyword arguments for Reference.create()."""

    description: str
    geometry: Geometry
    id: str
    quantity: str
    radius: float
    scope: Literal["footprint"]
    unit: str
    value: float


class _ReferenceUpdate(TypedDict, total=False):
    """Schema-derived partial updates for Reference."""

    description: str | None
    geometry: Geometry | None
    id: str | None
    quantity: str | None
    radius: float | None
    scope: Literal["footprint"] | None
    type: str | None
    unit: str | None
    value: float | None


class Reference(_Object):
    """Generated nested value object; unknown JSON members are preserved."""

    _members: ClassVar[dict[str, str]] = {
        "description": "description",
        "geometry": "geometry",
        "id": "id",
        "quantity": "quantity",
        "radius": "radius",
        "scope": "scope",
        "type": "type",
        "unit": "unit",
        "value": "value",
    }

    @classmethod
    def create(
        cls,
        *,
        type: str,
        **_options: Unpack[_ReferenceCreate],
    ) -> Reference:
        """Create a value from required members and typed optional keywords."""
        _values: dict[str, object] = {
            "type": type,
            **_options,
        }
        unknown = _values.keys() - cls._members.keys()
        if unknown:
            raise TypeError(f"Unknown fields: {sorted(unknown)}")
        return cls(
            {cls._members[name]: _encode(value) for name, value in _values.items()}
        )

    def apply(self, **values: Unpack[_ReferenceUpdate]) -> None:
        """Update supplied members; omitted values are preserved and None removes."""
        self._apply(values)

    @property
    def description(self) -> str | None:
        "description"
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast("str | None", self.properties.get("description"))

    @description.setter
    def description(self, value: str | None) -> None:
        if value is None:
            self.properties.pop("description", None)
        else:
            self.properties["description"] = _encode(value)

    @property
    def geometry(self) -> Geometry | None:
        "geometry"
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast(
            "Geometry | None",
            _decode(self.properties.get("geometry"), ["object", "Geometry"]),
        )

    @geometry.setter
    def geometry(self, value: Geometry | None) -> None:
        if value is None:
            self.properties.pop("geometry", None)
        else:
            self.properties["geometry"] = _encode(value)

    @property
    def id(self) -> str | None:
        "id"
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast("str | None", self.properties.get("id"))

    @id.setter
    def id(self, value: str | None) -> None:
        if value is None:
            self.properties.pop("id", None)
        else:
            self.properties["id"] = _encode(value)

    @property
    def quantity(self) -> str | None:
        "quantity"
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast("str | None", self.properties.get("quantity"))

    @quantity.setter
    def quantity(self, value: str | None) -> None:
        if value is None:
            self.properties.pop("quantity", None)
        else:
            self.properties["quantity"] = _encode(value)

    @property
    def radius(self) -> float | None:
        "radius"
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast("float | None", self.properties.get("radius"))

    @radius.setter
    def radius(self, value: float | None) -> None:
        if value is None:
            self.properties.pop("radius", None)
        else:
            self.properties["radius"] = _encode(value)

    @property
    def scope(self) -> Literal["footprint"] | None:
        "scope"
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast("Literal['footprint'] | None", self.properties.get("scope"))

    @scope.setter
    def scope(self, value: Literal["footprint"] | None) -> None:
        if value is None:
            self.properties.pop("scope", None)
        else:
            self.properties["scope"] = _encode(value)

    @property
    def type(self) -> str:
        "type"
        if "type" not in self.properties:
            raise pystac.STACError("Missing required property: type")
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast("str", self.properties.get("type"))

    @type.setter
    def type(self, value: str | None) -> None:
        if value is None:
            self.properties.pop("type", None)
        else:
            self.properties["type"] = _encode(value)

    @property
    def unit(self) -> str | None:
        "unit"
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast("str | None", self.properties.get("unit"))

    @unit.setter
    def unit(self, value: str | None) -> None:
        if value is None:
            self.properties.pop("unit", None)
        else:
            self.properties["unit"] = _encode(value)

    @property
    def value(self) -> float | None:
        "value"
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast("float | None", self.properties.get("value"))

    @value.setter
    def value(self, value: float | None) -> None:
        if value is None:
            self.properties.pop("value", None)
        else:
            self.properties["value"] = _encode(value)


class Geometry(_Object):
    """Generated nested value object; unknown JSON members are preserved."""

    _members: ClassVar[dict[str, str]] = {
        "coordinates": "coordinates",
        "type": "type",
    }

    @classmethod
    def create(
        cls,
        *,
        coordinates: list[Any],
        type: Literal["Point", "MultiPoint", "Polygon", "MultiPolygon"],
    ) -> Geometry:
        """Create with typed members; omitted optionals are not written.

        Explicit None writes null. Validate the STAC object to check value constraints.
        """
        _values = {
            "coordinates": coordinates,
            "type": type,
        }
        return cls(
            {
                key: _encode(value)
                for key, value in _values.items()
                if not isinstance(value, _Unset)
            }
        )

    def apply(
        self,
        *,
        coordinates: list[Any] | _Unset | None = _UNSET,
        type: Literal["Point", "MultiPoint", "Polygon", "MultiPolygon"]
        | _Unset
        | None = _UNSET,
    ) -> None:
        """Update supplied members; omitted values are preserved and None removes."""
        self._apply(
            {
                "coordinates": coordinates,
                "type": type,
            }
        )

    @property
    def coordinates(self) -> list[Any]:
        "coordinates"
        if "coordinates" not in self.properties:
            raise pystac.STACError("Missing required property: coordinates")
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast("list[Any]", self.properties.get("coordinates"))

    @coordinates.setter
    def coordinates(self, value: list[Any] | None) -> None:
        if value is None:
            self.properties.pop("coordinates", None)
        else:
            self.properties["coordinates"] = _encode(value)

    @property
    def type(self) -> Literal["Point", "MultiPoint", "Polygon", "MultiPolygon"]:
        "type"
        if "type" not in self.properties:
            raise pystac.STACError("Missing required property: type")
        # Schema-derived typing at the unvalidated PySTAC JSON boundary.
        return cast(
            "Literal['Point', 'MultiPoint', 'Polygon', 'MultiPolygon']",
            self.properties.get("type"),
        )

    @type.setter
    def type(
        self, value: Literal["Point", "MultiPoint", "Polygon", "MultiPolygon"] | None
    ) -> None:
        if value is None:
            self.properties.pop("type", None)
        else:
            self.properties["type"] = _encode(value)


_MODELS: dict[str, type[_Object]] = {
    "Reference": Reference,
    "Geometry": Geometry,
}


class MeasurementReferenceExtension(
    PropertiesExtension,
    ExtensionManagementMixin[pystac.Item | pystac.Collection | pystac.Catalog],
    Generic[T],
):
    """Typed property wrapper; use ext() to check/register the extension.

    Setters preserve JSON representations, including date/time strings and nested
    dictionaries. None removes a property; set_null() explicitly writes JSON null.
    Validate the owning STAC object to enforce full schema constraints.
    """

    def __init__(self, obj: T, target: str) -> None:
        """Bind a schema-supported STAC object's metadata for live updates."""
        self.obj: T = obj
        self._target = target
        self.additional_read_properties: list[dict[str, Any]] | None = None
        if isinstance(obj, (pystac.Item, pystac.ItemAssetDefinition)):
            self.properties = obj.properties
        else:
            self.properties = obj.extra_fields
        if isinstance(obj, pystac.Asset) and isinstance(obj.owner, pystac.Item):
            self.additional_read_properties = [obj.owner.properties]

    @classmethod
    def get_schema_uri(cls) -> str:
        """The canonical schema identifier used for extension registration."""
        return SCHEMA_URI

    @classmethod
    def has_extension(cls, obj: pystac.STACObject) -> bool:
        """Check this exact schema version; migrations are not generated."""
        return SCHEMA_URI in (obj.stac_extensions or [])

    @classmethod
    def ext(
        cls, obj: T, add_if_missing: bool = False
    ) -> MeasurementReferenceExtension[T]:
        """Wrap a schema-supported object and optionally register its extension."""
        target = _target_for(obj)
        if isinstance(obj, (pystac.Asset, pystac.ItemAssetDefinition, pystac.Link)):
            cls.ensure_owner_has_extension(obj, add_if_missing)
        else:
            cls.ensure_has_extension(obj, add_if_missing)
        return cls(obj, target)

    def _check_field(self, key: str) -> None:
        if self._target not in FIELD_TARGETS[key]:
            raise pystac.ExtensionTypeError(f"{key} does not apply to {self._target}")

    def clear(self, name: str) -> None:
        """Remove a field using its generated Python attribute name."""
        key = FIELD_NAMES[name]
        self._check_field(key)
        self.properties.pop(key, None)

    def set_null(self, name: str) -> None:
        """Write explicit JSON null; schema validation checks whether it is permitted."""
        key = FIELD_NAMES[name]
        self._check_field(key)
        self._set_property(key, None, pop_if_none=False)

    def validate(self) -> None:
        """Validate the whole Item/Collection against this extension's schema.

        Assets are validated through their owner; unowned assets cannot be checked.
        STAC core validation remains available separately through obj.validate().
        """
        from jsonschema import FormatChecker
        from jsonschema.validators import validator_for

        obj = self.obj
        if isinstance(obj, (pystac.Asset, pystac.ItemAssetDefinition, pystac.Link)):
            document = _validation_document(obj.owner)
        else:
            document = obj.to_dict()
        validator_for(SCHEMA)(SCHEMA, format_checker=FormatChecker()).validate(document)

    def apply(self, **values: Any) -> None:
        """Update only supplied fields; omitted fields are preserved.

        Keys are generated Python attribute names. Unknown or inapplicable fields
        are rejected before mutation. Validate the STAC object to check values afterwards.
        """
        for name in values:
            if name not in FIELD_NAMES:
                raise TypeError(f"Unknown extension field: {name}")
            self._check_field(FIELD_NAMES[name])
        for name, value in values.items():
            setattr(self, name, value)

    @property
    def references(self) -> list[Reference] | None:
        "mref:references"
        self._check_field("mref:references")
        if "mref:references" in self.properties:
            return cast(
                "list[Reference] | None",
                _decode(
                    self.properties["mref:references"],
                    ["list", ["object", "Reference"]],
                ),
            )
        return cast(
            "list[Reference] | None",
            _decode(
                self._get_property("mref:references", object),
                ["list", ["object", "Reference"]],
            ),
        )

    @references.setter
    def references(self, value: list[Reference] | None) -> None:
        self._check_field("mref:references")
        self._set_property("mref:references", _encode(value))
