# Development installation

While Rucio can be installed from PyPI, most practical use cases require
the [gfal2-python](https://pypi.org/project/gfal2-python/) or xrootd-client
package to access the storage elements and the [voms](https://github.com/italiangrid/voms) package to generate X509 proxy certificates for authentication with the storage elements.

An easy way to install all required software is to run
```bash
conda create -n snakemake-storage-plugin-rucio-dev -c conda-forge xrootd python-gfal2 voms poetry
conda activate snakemake-storage-plugin-rucio-dev
poetry install --extras dev
pre-commit install
```

Alternatively, you can install xrootd-client, gfal2 and voms from your system package manager, and install the Python dependencies with `poetry install --extras dev`. Only
xrootd-client is required for running the tests against the Rucio demo deployment
used in CI, gfal2 is required for running the examples from the README.

Using poetry inside a conda environment may not work as expected as poetry
may overwrite the packages installed by conda, but the snakemake plugins use
poetry by default for managing their dependencies so this is kept for consistency.
It is not recommended to use any conda commands after the initial `conda create`,
except for `conda activate`.

# Running code quality checks and tests

The code quality checks can be run with the command:
```bash
pre-commit run --all
```

The tests can be run with the command:

```bash
pytest --cov
```

If no [`RUCIO_CONFIG`](https://rucio.github.io/documentation/user/configuring_the_client#rucio_config)
environmental variable is defined, tests that require connecting to a Rucio server
will be skipped. The configuration file needs to contain information from the
[client](https://rucio.github.io/documentation/operator/configuration_parameters#client_config)
section. At least `rucio_host`, `auth_host`, `account`, and `auth_type` are required.

> [!WARNING]
> Most tests need a Rucio server. Without `RUCIO_CONFIG` they are skipped,
> so a passing test run does not show that your changes work. Check the number
> of skipped tests in the pytest summary, or run `pytest -rs` to see which
> tests were skipped and why.

The tests have been parametrized with default parameters matching the
[Rucio demo deployment](https://rucio.cern.ch/documentation/operator/setting_up_demo#using-the-environment-including-storage)
[used in CI](.github/workflows/ci.yml).
To use another Rucio deployment for testing, you can create a file
`tests/site-config.json` to override the default parameters. For example:
```json
{
    "scope": "testing",
    "file": "test101.txt",
    "download_rse": null,
    "upload_rse": "NIKHEF"
}
```

# Commit messages and merges

When committing, always use [Conventional Commit Messages](https://www.conventionalcommits.org/).
These are used by the [Release Please](https://github.com/googleapis/release-please) action
to generate the changelog. Use squash merges to keep the commit history clean.

# Making a release

Merge the pull request opened by the [Release Please](https://github.com/googleapis/release-please)
[GitHub Action](.github/workflows/release-please.yml).

# AI Policy

We support the use of AI tools to help prepare issues, pull
requests, reviews, or comments. We expect everyone interacting with
this repo to follow the below policy whenever they use AI tools.

*AI-generated content in comments, issues, or pull requests must be clearly
disclosed and contained*, either under a section heading that labels it as
AI-generated or in a code or quote block.
AI-generated content must
be accompanied by human commentary explaining its relevance. For example:
"Codex produced the following analysis: `<insert codex output here>`, so I
believe that \<insert human analysis here\>".

*Please do not respond to comments and questions by pasting raw or lightly reviewed
AI-generated text.* Other users' comments and questions are requests for your
understanding, reasoning, and judgment. Unreviewed AI output shifts the burden of
verification onto the other party and can make discussions slower, noisier, or
misleading.

*For pull requests, please carefully read the code before submitting it for
review*, especially if AI tools helped write or rewrite it. Make sure the
implementation is something you understand, that the important ideas are clear,
and that the code is high quality. AI-generated code can sometimes be overly
complex, indirect, inconsistent, or include artifacts that obscure the main idea.
Before submitting, simplify where possible and make sure the core change is easy
for maintainers to review. If your pull request is not ready for review, please use the
GitHub draft pull request feature.

All contributions should involve a human who understands and can take
responsibility for the work produced with AI assistance. *We do not accept
contributions created by fully autonomous agents*, and we may close pull requests
that appear to have been generated without meaningful human involvement.

We thank the pytorch developers for their
[AI policy](https://github.com/pytorch/pytorch/blob/main/AI_POLICY.md), upon
which this document is largely based.
