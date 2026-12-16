# Agent instructions

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the development setup, how to run
checks and tests, and the commit conventions.

Follow the [AI policy](CONTRIBUTING.md#ai-policy) when helping to prepare issues,
pull requests, reviews, or comments.

## Setup

- Install the Python dependencies with `poetry install --extras dev`. Don't
  install packages with `pip` or `conda`.
- The tests need the XRootD command-line client (`xrdcp`, `xrdfs`): Rucio uses it
  to download from the demo deployment's storage. It comes from the system
  package manager (`xrootd-client`) or conda-forge (`xrootd`). `gfal2` and
  `voms` are only needed for the README examples and for real storage, not for
  the tests. If a tool is missing, say so instead of installing it.

## Testing

- To run the full test suite, start the Rucio demo deployment and set
  `RUCIO_CONFIG=ci/rucio/rucio.cfg`, `X509_CERT_DIR` and `X509_USER_PROXY`.
  The `testing` job in [.github/workflows/ci.yml](.github/workflows/ci.yml)
  shows how.
- Without `RUCIO_CONFIG`, every test that needs a Rucio server is skipped. A
  passing run then does not show that your change works.

## Before you report a change as done

- Run `pre-commit run --all` and `pytest --cov`. Check the number of skipped
  tests, and say so when you report results.

## Commits and releases

- Write commit messages and PR titles as
  [Conventional Commits](https://www.conventionalcommits.org/). Release Please
  uses them to generate the changelog.
- Don't edit `CHANGELOG.md` or the version in `pyproject.toml`. Release Please
  manages both.
