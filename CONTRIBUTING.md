# Contributing to Papilio Tabular

Use Python 3.11–3.14 and pip 25.1 or later. Run verification from checkout.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade 'pip>=25.1'
python -m pip install --group dev '.[all]'
python -m ruff check .
python -m ruff format --check .
python -m pyright --pythonpath "$(command -v python)"
python -m pytest
python -m build
python -m twine check --strict dist/*
```

Exercise each optional format from its installed wheel outside the checkout.
Test valid and invalid records, error locations, resource cleanup, and
transactional replacement where a format provides it. Do not require
network services or another Papilio package for the runtime tests.

## Publishing

After release approval, configure the GitHub `pypi` environment and a
[PyPI Pending Publisher](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
for project `papilio-tabular`, owner `amupouya`, repository `papilio-tabular`,
workflow `ci.yml`, and environment `pypi`. Ordinary pushes and tag checks do
not publish. Dispatch the workflow on the verified version tag with
`publish=true` to upload the verified distributions.
