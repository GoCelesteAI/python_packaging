# Python Packaging & Distribution

Demo code from Python Tutorial Lesson 40 — Packaging & Distribution.

## Topics Covered

- **Package Structure** — `src/` layout with `__init__.py` and `pyproject.toml`
- **Building** — Creating wheel and source distributions with `python3 -m build`
- **Installing** — Installing from local wheel files with `pip install`
- **CLI Entry Points** — Creating command-line tools with `[project.scripts]`

## Project Structure

```
src/mathtools/
  __init__.py       # Package marker with version and re-exports
  calculator.py     # add, subtract, multiply, divide functions
  cli.py           # Command-line interface using argparse
pyproject.toml      # Build configuration and metadata
test_install.py     # Test script to verify installation
```

## Quick Start

```bash
# Install build tool
pip install build

# Build the package
python3 -m build

# Install the wheel
pip install dist/mathtools-0.1.0-py3-none-any.whl

# Test the package
python3 test_install.py

# Use the CLI
mathtools add 5 3
mathtools mul 7 8
mathtools div 10 0
```

## Watch the Tutorial

This code accompanies [Python Tutorial Lesson 40](https://www.youtube.com/@GoCelesteAI) on the GoCelesteAI YouTube channel.
