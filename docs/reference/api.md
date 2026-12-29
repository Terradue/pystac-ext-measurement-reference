# Python API

Import from `pystac.extensions.mref`. Call
`MeasurementReferenceExtension.ext(item, add_if_missing=True)` to register
the schema. Use `Reference.create()` and `Geometry.create()` to populate
the [reference fields](fields.md).

::: pystac.extensions.mref
    options:
      members:
        - MeasurementReferenceExtension
        - Reference
        - Geometry
        - SCHEMA_URI
      inherited_members: false
      show_root_heading: true
      show_signature_annotations: true
