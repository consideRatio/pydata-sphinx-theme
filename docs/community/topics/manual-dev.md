(manual-environment)=

# Set up a manual development environment

If you prefer not to use automation tools like `tox`, or want to have more control over the specific version of packages that you'd like installed,
you may set your local development environment manually.

To do so, follow the instructions on this page.

## Create a new development environment

This is optional, but it's best to start with a fresh development environment so that you've isolated the packages that you're using for this repository.

To do so, use a tool like [conda](https://docs.conda.io/en/latest/), [mamba](https://github.com/mamba-org/mamba), or [virtualenv](https://virtualenv.pypa.io/).

## Pre-requisites

Before you start, ensure that you have the following installed:

- Python >= 3.11
- [Pandoc](https://pandoc.org/): we use `nbsphinx` to support notebook (`.ipynb`) files in the documentation, which requires [installing Pandoc](https://pandoc.org/installing.html) at a system level (or within a Conda environment).

## Clone the repository locally

First clone this repository from the `pydata` organization, or from a fork that you have created:

```console
$ git clone https://github.com/pydata/pydata-sphinx-theme
$ cd pydata-sphinx-theme
```

## Install this theme locally

Next, install this theme locally so that we have the necessary dependencies to build the documentation and testing suite:

```console
$ pip install -e ".[dev]"
```

Note that the `sphinx-theme-builder` will automatically install a local copy of `nodejs` for building the theme's assets.
This will be placed in a `.nodeenv` folder.

## Build the documentation

To manually build the documentation, run the following command:

```console
$ sphinx-build docs docs/_build/html
```

## Compile web assets (JS/CSS)

To compile the JavaScript and CSS assets for the theme, run the following command:

```console
$ stb compile
```

This will compile everything in the `src/pydata_sphinx_theme/assets` folder and place them in the appropriate places in our theme's folder structure.

## Build a package without network access

To build the theme where downloads aren't allowed, for example for a Linux distribution, first install `build`, `sphinx-theme-builder`, `Babel`, and Node.js with `npm`.
Node.js should be the version declared as `node-version` in `pyproject.toml`. Babel is needed to compile the translations.

Then fill npm's cache (`~/.npm` by default) from a checkout of the same version, on a computer with network access and the same platform:

```console
$ npm ci
```

With that cache in place, build from a clean checkout without network access:

```console
$ export STB_USE_SYSTEM_NODE=true npm_config_offline=true
$ python -m build --no-isolation
```

To use another patch version or an older minor version of Node.js, also set `STB_RELAX_NODE_VERSION_CHECK=true`.
Other major versions and newer minor versions are still rejected.
See [Sphinx Theme Builder's documentation](https://sphinx-theme-builder.readthedocs.io/en/latest/build-process.html#controlling-nodejs) for more about the `STB_` variables.

## Start a live server to build and serve your documentation

To manually open a server to watch your documentation for changes, build them, and display them locally in a browser, run this command:

```console
$ stb serve docs --open-browser
```

## Manually run the tests

To manually run the tests for this theme, first set up your environment locally, and then run:

```console
$ pytest
```
