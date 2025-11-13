# Claude AI Assistance Log

This document tracks changes and improvements made to the project with the assistance of Claude AI.

## 2025-11-13: Python Standards Restructuring

### Overview
Restructured the project to follow Python packaging standards and best practices.

### Changes Made

#### 1. Package Structure
- Created proper Python package structure under `src/rss_to_html/`
- Changed package name from `rss-to-html` to `rss_to_html` (underscores instead of hyphens)
- Added `__init__.py` to make it a proper Python package
- Added `__main__.py` for package entry point

#### 2. Code Organization
- Refactored monolithic `rss-to-html.py` into modular components:
  - `converter.py`: Main converter class with RSS fetching and HTML rendering logic
  - `utils.py`: Utility functions (has_attribute, sanitize_content)
  - `__main__.py`: Entry point with proper error handling
- Improved code structure with proper class-based design
- Added comprehensive docstrings following Google style

#### 3. Modern Python Packaging
- Created `pyproject.toml` following PEP 517/518/621 standards
- Configured setuptools backend for building
- Defined project metadata, dependencies, and entry points
- Added console script entry point: `rss-to-html` command

#### 4. Project Layout
- Moved `templates/` directory to project root (better separation of code and data)
- Moved `application.cfg.dist` to project root
- Maintained `requirements.txt` for compatibility

#### 5. Docker Updates
- Updated Dockerfile to use new package structure
- Changed entrypoint to use `python3 -m rss_to_html`
- Optimized Docker build with proper pip install

#### 6. Documentation Updates
- Updated README.md with new installation and usage instructions
- Added multiple execution methods (package install, direct run, Docker)
- Updated GitHub Actions example

### Benefits

1. **Standards Compliance**: Follows PEP standards and Python best practices
2. **Better Maintainability**: Modular code is easier to understand and modify
3. **Improved Testability**: Separated concerns make unit testing simpler
4. **Professional Structure**: Matches expectations for open-source Python projects
5. **Easier Distribution**: Can be installed with pip and distributed on PyPI
6. **Better Entry Points**: Multiple ways to run the application

### Usage

After these changes, the package can be used in multiple ways:

```bash
# Install as a package
pip install -e .

# Run as a module
python3 -m rss_to_html

# Run as a command (if installed)
rss-to-html

# Run with Docker
docker run adrienbricchi/rss-to-html:latest
```

### File Structure

```
.
├── src/
│   └── rss_to_html/
│       ├── __init__.py
│       ├── __main__.py
│       ├── converter.py
│       └── utils.py
├── templates/
│   └── card_template_fr.j2
├── pyproject.toml
├── requirements.txt
├── application.cfg.dist
├── Dockerfile
├── README.md
├── LICENSE.md
└── CLAUDE.md
```

### Notes

- The original `src/rss-to-html.py` has been removed
- All functionality has been preserved in the new modular structure
- Configuration file paths remain compatible with existing setups
