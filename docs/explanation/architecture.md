# Architecture

## Where the data lives

The extension runs inside the calling Python process. PySTAC owns the Item,
its Assets and their JSON dictionaries. The extension adds typed access to
these dictionaries and ships the proposal schema in the same wheel.

```text
Python application
    └── MeasurementReferenceExtension
        ├── Item.properties or Asset.extra_fields → mref:references
        │   └── Reference → Geometry
        └── validate() → serialized Item → jsonschema + mref-schema.json
```

Registration belongs to the Item even when only an Asset declares references.
A detached Asset can hold local metadata, but registration and full validation
require an owner. Collection Assets are outside the proposal's scope.

## Inheritance and edits

A missing Asset field causes a lookup in Item properties. An explicit Asset
array replaces the full default, so a shared station must be repeated if an
Asset also needs its own checkpoint. Clearing the override restores the
lookup. Explicit JSON null blocks inheritance and fails validation.

Reading an array creates a new list of wrappers around the stored dictionaries.
Changing a wrapper edits its backing dictionary, which may belong to the Item.
To isolate an Asset, assign the inherited array back to the Asset before
editing its entries. To add or remove a list entry, assign the changed list
back to the extension.

## Generation and validation

The generator needs a common record shape to expose typed members.
`scripts/generate.py` removes the geometry-or-scope choice from the in-memory
model input and makes the conditional coordinates array visible. The packaged
schema retains the original constraints.

This separation allows incremental edits. Calling `validate()` serializes the
whole Item and checks every declared array against the local Draft-07 schema.
A valid Item default cannot hide an invalid Asset. STAC core validation and
scientific checks such as the independence of a checkpoint remain separate.
