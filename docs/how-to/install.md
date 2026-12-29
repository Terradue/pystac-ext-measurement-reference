# Install the extension

Use Python 3.11 or newer. From the repository root, create a virtual environment
and install the local package.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install .
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.
Verify that PySTAC can import the extension.

```python
from pystac.extensions.mref import MeasurementReferenceExtension

print(MeasurementReferenceExtension.get_schema_uri())
```

Expect `https://stac-extensions.github.io/measurement-reference/v0.1.0/schema.json`.
The [first steps tutorial](../tutorials/first-steps.md) uses the bundled
schema and requires no network access after installation.
