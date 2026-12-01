# my-package

[![CI](https://github.com/winplaybox-npm/my-package/actions/workflows/ci.yml/badge.svg)](https://github.com/winplaybox-npm/my-package/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/my-package.svg)](https://pypi.org/project/my-package/)

One-sentence description of what the package does and why it exists.

## Install

```sh
pip install my-package
```

## Usage

```python
from my_package import greet

greet("world")  # 'Hello, world!'
```

## API

Document every public function or type, its parameters, return value and errors.

## Development

```sh
python -m venv .venv && . .venv/bin/activate
pip install pytest mypy ruff build twine -e .
ruff check . && ruff format --check .
mypy
pytest
python -m build && twine check --strict dist/*
```

## Releasing

Update the version and `CHANGELOG.md`, then create a GitHub release `vX.Y.Z`. `publish.yml` publishes to PyPI through trusted publishing (OIDC). No API token is used.

## License

MIT
