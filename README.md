# Scientific Python Foundations

A practical learning project focused on scientific Python,
reproducible computational workflows, and industrial data science.

## Objectives

- Develop proficiency in scientific Python.
- Build reproducible computational environments.
- Implement statistical process monitoring methods.
- Apply software engineering and testing practices.

## Technology Stack

- Python 3.12
- uv
- NumPy
- SciPy
- Pandas
- Matplotlib
- Jupyter
- pytest
- Ruff

## Environment Setup

Install uv, then run:

```bash
uv sync --locked
```

## Usage

Validate the package installation:

```bash
uv run scientific-python-foundations
```

Launch JupyterLab:

```bash
uv run jupyter lab
```

## Project Structure

```text
scientific-python-foundations/
├── notebooks/
├── src/
├── pyproject.toml
├── uv.lock
└── README.md
```

## Statistical Functions

The package currently provides:

- Arithmetic mean calculation.
- Sample variance calculation using Bessel's correction.
- Input validation for empty or insufficient datasets.

Additional statistical process monitoring functions
are under development.

## Project Status

The project is currently in the scientific Python foundations phase.
Statistical functions are being developed and validated against NumPy.

## Reproducibility

The computational environment is managed using uv.
Dependencies are version-controlled through `pyproject.toml`
and `uv.lock` to support consistent environment reconstruction.

