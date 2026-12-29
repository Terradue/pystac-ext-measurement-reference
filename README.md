# Measurement Reference PySTAC extension

[![PyPI - Version](https://img.shields.io/pypi/v/pystac-ext-measurement-reference.svg)](https://pypi.org/project/pystac-ext-measurement-reference)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/pystac-ext-measurement-reference.svg)](https://pypi.org/project/pystac-ext-measurement-reference)
[![GitHub Actions Workflow Status](https://img.shields.io/github/actions/workflow/status/terradue/pystac-ext-measurement-reference/package.yaml?branch=main&event=push&label=build&logo=githubactions)](https://github.com/terradue/pystac-ext-measurement-reference/actions/workflows/package.yaml?query=branch%3Amain)

Record measurement baselines, calibration sites and validation checkpoints on
PySTAC Items and their Assets. This package implements the
[Measurement Reference v0.1.0 proposal](https://github.com/Terradue/measurement-reference)
for STAC 1.1.0. Install from this checkout with Python 3.11 or newer using
`python -m pip install .`.

## Project conventions

The package uses Hatch, a typed module under `pystac.extensions.mref`,
Diátaxis documentation, Task and GitHub Actions.

## Documentation

Read the [project documentation](https://terradue.github.io/pystac-ext-measurement-reference/)
or open the [first steps tutorial](docs/tutorials/first-steps.md),
[Asset override guide](docs/how-to/use-extension.md) and
[field reference](docs/reference/fields.md) in this checkout.

Preview the site locally with

```bash
python -m pip install -e . "mkdocs<2" "mkdocstrings[python]" pymdown-extensions
mkdocs serve
```

## Contribute

[Report an issue](https://github.com/Terradue/pystac-ext-measurement-reference/issues)
or submit a pull request with tests for changes in behavior.

### Local quality checks

Run `task check` for pytest, Ruff, strict mypy and Bandit, and `task build`
for the wheel and source distribution. Both use Hatch.

The schema and the 11 test examples come from
[Terradue/measurement-reference at 2a0fc68](https://github.com/Terradue/measurement-reference/tree/2a0fc68955bde8aaa2fa2838034ba231b924226a)
under Apache-2.0. To regenerate the module in a development environment, run

```sh
python -m pip install 'git+https://github.com/Terradue/pystac-ext-generator.git@59a516030d6742f0d46a9eefee470289f1669443'
task generate
```

The generation script exposes conditional coordinates and the common reference
record to the type generator. It keeps the original schema for validation and
restricts owned Assets to Items.

### GitHub Actions

Pull requests run the package checks on Python 3.11–3.14 and build the
documentation. On relevant pushes to main, develop or master, MkDocs publishes
to the `gh-pages` branch. Configure GitHub Pages to serve its root directory. To enable PyPI releases, configure a trusted publisher for
`Terradue/pystac-ext-measurement-reference`, workflow `package.yaml`,
environment `release`. Pushing a tag such as `v0.1.0` triggers publication
only when the version matches Hatch and every matrix job succeeds.

## License

[![Apache License, Version 2.0](https://img.shields.io/badge/license-Apache%20License%202.0-blue)](LICENSE)
