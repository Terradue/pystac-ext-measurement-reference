# Measurement Reference fields

The [v0.1.0 proposal](https://github.com/Terradue/measurement-reference)
uses the prefix `mref`. Register
`https://stac-extensions.github.io/measurement-reference/v0.1.0/schema.json`
in the Item's `stac_extensions`.

## Placement

Supply a non-empty `mref:references` array in Item properties, directly on
at least one Item Asset, or both. Every occurrence must be valid. An Asset
array replaces the entire Item default. Array order conveys no priority.
Collections, Item Asset Definitions, bands and the Item root are outside scope.

## Reference object

Member names inside each array entry are unprefixed. All strings must be non-empty.

| Member | JSON type | Meaning and constraints |
| --- | --- | --- |
| `type` | string | Required purpose. See the vocabulary below. |
| `id` | string | Optional identifier such as a station code. |
| `geometry` | object | Explicit GeoJSON location or area. Use exactly one of this and `scope`. |
| `scope` | string | Only `footprint` is defined. |
| `radius` | number | Positive finite distance in metres around a Point only. |
| `quantity` | string | Measured quantity. Required with `value`. |
| `value` | number | Assigned scalar, including zero or negative values. |
| `unit` | string | Measurement unit. Required with `value`. |
| `description` | string | Explanation of the selection or interpretation. |

## Purposes

Use `baseline` for relative measurements, `calibration` for estimating
corrections, `georeferencing` for spatial control and `validation` for
independent checks. A point used to fit a correction cannot independently
validate that fit. Custom purposes are allowed. Explain them in `description`.

## Geometry and scope

Supported geometries are Point, MultiPoint, Polygon and MultiPolygon.
Positions contain WGS 84 longitude and latitude in degrees, optionally
followed by ellipsoidal height in metres. Longitude ranges from −180 to 180
and latitude from −90 to 90. Rings require at least four positions and must
close. Check closure separately because the schema only enforces ring length
and position structure.

An inherited footprint retains the Item's extent. An explicit Asset footprint
uses its own coverage when available and otherwise uses the Item's geometry.
An external station can lie outside the footprint. Setting a reference leaves
the Item geometry and bounding box unchanged.
